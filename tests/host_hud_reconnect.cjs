'use strict';
const assert = require('node:assert/strict');
const {EventEmitter} = require('node:events');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const origin = 'http://localhost:30123';
const sender = {senderFrame: {url: origin + '/'} , sender: {}};
const workers = [], timers = new Set();
let invoke;

function spawn() {
    const child = new EventEmitter();
    child.stdout = new EventEmitter();
    child.stdin = new EventEmitter();
    child.stdin.end = () => {};
    child.requests = [];
    child.stdin.write = line => child.requests.push(JSON.parse(line));
    child.kill = () => { child.stopped = true; };
    child.reply = (request, result) => child.stdout.emit('line', JSON.stringify({id:request.id, ok:true, result}));
    workers.push(child);
    return child;
}

const scope = {Object, URL, module:{exports:{}}, process:{resourcesPath:'/fixture', env:{}},
    setTimeout(callback, delay) {
        const timer = {callback, delay, unref() {}};
        timers.add(timer);
        return timer;
    },
    clearTimeout: timer => timers.delete(timer),
    require(name) {
        const modules = {
            electron:{app:new EventEmitter(), ipcMain:{handle(_channel, handler) { invoke = handler; }}},
            'node:child_process':{spawn},
            'node:fs':{readFileSync:() => '{"python":"/fixture/python"}'},
            'node:readline':{createInterface:({input}) => input},
            './utils':{isLocalHubTopFrame:() => true},
            './authBootstrap':{getActiveLsBaseUrl:() => origin},
        };
        return modules[name] || require(name);
    },
};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../macos/desktop-hud.cjs'), 'utf8'), scope);
scope.module.exports.register();
const call = (method, args = {}) => invoke(sender, method, args);
const expire = delay => {
    const timer = [...timers].find(item => item.delay === delay);
    assert(timer, `missing timeout ${delay}`);
    timers.delete(timer);
    timer.callback();
};

(async () => {
    const hung = call('snapshot');
    expire(25000);
    await assert.rejects(hung, /响应超时/);
    const [first] = workers;
    const pendingRead = call('snapshot');
    const readRejected = assert.rejects(pendingRead, /连接已断开/);
    const recovered = call('reconnect');
    await readRejected;
    assert.equal(first.stopped, true);
    const second = workers[1];
    first.reply(first.requests[1], {tasks:[], stale:true});
    first.emit('close');
    second.reply(second.requests[0], {tasks:[], translation:{configured:true}});
    assert.equal((await recovered).translation.configured, true);

    const write = call('app_save_prefs', {remove_key:true});
    await assert.rejects(call('reconnect'), /本地写入尚未完成/);
    expire(120000);
    await assert.rejects(write, /结果未知/);
    const reconnected = call('reconnect');
    const third = workers[2];
    assert.deepEqual(third.requests.map(request => request.method), ['snapshot']);
    third.reply(third.requests[0], {tasks:[]});
    await reconnected;
    console.log('HUD 重连、旧进程隔离与写入防重放通过');
})().catch(error => { console.error(error); process.exitCode = 1; });
