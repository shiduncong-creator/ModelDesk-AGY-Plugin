"""React and trajectory bindings for supported desktop renderers."""

import re


# Each old spelling is used only in ModelDesk's own source. A known spelling in
# the host is insufficient: minification reuses names in unrelated scopes.
# Check the defining behaviour and its data flow before installing this profile.
BINDINGS = {
    "sea": "xea", "Jg": "Ng", "$ca": "ada", "scc": "bhc",
    "fl": "wl", "eJ": "UJ", "yd": "zd", "el": "vl", "sB": "aC",
    "Wl": "nm", "Ozb": "zBb", "zy": "hz", "gf": "jf",
    "ql": "Hl", "Xk": "ll", "YBc": "$Gc", "x_": "QZ",
}
_SYMBOL = re.compile(r"(?<![\w$.])(?:" + "|".join(map(re.escape, BINDINGS)) + r")(?![\w$])")

V2352_GREETING = 'function jqd(){var a=bk().runtimeEnvironment.userCohort==="google",b=uK()?.homeGreetingMark'
# 2.35.2 renames renderer bindings. Translate only ModelDesk's templates and
# witnesses, then require exact matches in the unmodified host.
V2352_SYMBOLS = {
    "iqd": "jqd", "hqd": "iqd", "Lqd": "Mqd", "Vqd": "Wqd", "Yqd": "Zqd", "Zqd": "$qd",
    "KVc": "LVc", "VWc": "WWc", "jj": "kj", "Hpd": "Ipd", "Wgd": "Xgd",
    "rwd": "swd", "owd": "pwd", "ymd": "zmd", "zmd": "Amd", "omd": "pmd", "umd": "vmd", "vmd": "wmd",
    "WXc": "XXc", "XXc": "YXc",
    "hz": "gz", "Ng": "Og", "zd": "Ad", "ahc": "bhc", "bhc": "chc",
    "wl": "vl", "vl": "ul", "nl": "jl", "aC": "$B", "zBb": "ABb", "WD": "XD",
    "bE": "cE", "cE": "dE", "H6a": "I6a", "Rl": "Ql", "ll": "hl", "Hl": "Gl",
    "$Gc": "aHc", "WGc": "XGc", "YGc": "ZGc", "Hg": "Ig",
}
V236_MOUNT = 'function Ixd({overWallpaper:a=!1,className:b}={}){'
V236_GREETING = V236_MOUNT + 'var c=lk().runtimeEnvironment.userCohort==="google",d=jM()?.homeGreetingMark'
V236_SYMBOLS = {
    "E": "F", "hz": "Vn", "iqd": "Ixd", "hqd": "Hxd", "KVc": "$Mb", "VWc": "x1c",
    "NX": "tY", "Lqd": "myd", "jj": "wj", "NL": "GN", "omd": "Gsd",
    "ymd": "Vtd", "zmd": "Wtd", "umd": "Rtd", "vmd": "Std",
    "Hpd": "exd", "rwd": "hEd", "D4": "y4", "XXc": "A2c", "WXc": "z2c", "owd": "eEd",
    "Wgd": "Qmd", "Vqd": "wyd", "Yqd": "zyd", "Zqd": "Ayd",
    "xea": "yea", "Ng": "Vg", "zea": "Aea", "ada": "cda", "bhc": "Hvc", "ahc": "Gvc",
    "wl": "Cl", "UJ": "JL", "TJ": "IL", "vl": "Bl", "nl": "xl", "Lqa": "sra", "Kqa": "rra",
    "aC": "ND", "nm": "Wo", "zBb": "cPb", "WD": "NF", "hS": "GR", "bE": "SF", "cE": "TF",
    "H6a": "I$a", "Rl": "xo", "ll": "vl", "Hl": "no", "ud": "vd", "jf": "pf", "kf": "qf",
    "$Gc": "rNc", "xU": "DV", "d0": "y0", "WGc": "nNc", "YGc": "pNc",
    "QZ": "NP", "yK": "nM", "xK": "mM", "Hg": "Pg", "$X": "TP",
}
V237_MOUNT = 'function bAd({overWallpaper:a=!1,className:b}={}){'
V237_GREETING = V237_MOUNT + 'var c=rk().runtimeEnvironment.userCohort==="google",d=rM()?.homeGreetingMark'
V237_SYMBOLS = {
    "Vn": "bo", "Ixd": "bAd", "Hxd": "aAd", "$Mb": "fOb", "x1c": "p3c",
    "tY": "nY", "myd": "GAd", "wj": "Aj", "GN": "SN", "Gsd": "Kud",
    "Vtd": "dwd", "Wtd": "ewd", "Rtd": "j6", "Std": "$vd", "exd": "yzd",
    "hEd": "DGd", "y4": "UR", "A2c": "GRb", "z2c": "FRb", "eEd": "zGd", "Qmd": "vpd",
    "wyd": "QAd", "zyd": "TAd", "Ayd": "UAd", "K": "L",
    "Vg": "Xg", "zd": "Ad", "Hvc": "nxc", "Gvc": "mxc", "Cl": "Jl",
    "JL": "RL", "IL": "QL", "Bl": "Il", "xl": "El", "sra": "rra", "rra": "qra",
    "ND": "RD", "Wo": "$o", "cPb": "jQb", "NF": "TF", "GR": "xR",
    "SF": "YF", "TF": "ZF", "I$a": "K$a", "xo": "Do",
    "vl": "Cl", "no": "to", "vd": "sd", "pf": "of", "qf": "pf",
    "rNc": "jPc", "DV": "wV", "y0": "s0", "nNc": "fPc", "pNc": "hPc",
    "NP": "FP", "nM": "vM", "mM": "uM", "TP": "LP",
}
V238_MOUNT = 'function zRd({overWallpaper:a=!1,className:b}={}){'
V238_GREETING = V238_MOUNT + 'var c=Kk().runtimeEnvironment.userCohort==="google",d=iK()?.homeGreetingMark'
V238_SYMBOLS = {
    "bo": "yo", "bAd": "zRd", "aAd": "yRd", "fOb": "vYb", "p3c": "Chd",
    "nY": "xW", "GAd": "jSd", "Aj": "Mj", "SN": "IL",
    "dwd": "uNd", "ewd": "vNd", "Kud": "rMd", "j6": "m5", "$vd": "qNd",
    "DGd": "xYd", "UR": "UP", "GRb": "R0b", "FRb": "Q0b", "zGd": "tYd", "yzd": "VQd",
    "vpd": "aHd", "QAd": "ASd", "TAd": "DSd", "UAd": "ESd", "L": "M",
    "yea": "Dea", "Xg": "dh", "Aea": "Fea", "Cea": "Hea", "Ad": "Kd",
    "cda": "fda", "nxc": "eLc", "mxc": "dLc", "Jl": "dm", "RL": "PJ", "QL": "OJ",
    "Il": "cm", "El": "Zl", "rra": "Gra", "qra": "Fra", "RD": "OD", "$o": "tp",
    "jQb": "v_b", "TF": "Or", "xR": "wP", "YF": "Tr", "ZF": "Ur", "K$a": "dCa", "Do": "$o",
    "Cl": "Xl", "to": "Mo", "sd": "Hd", "of": "vf", "pf": "xf",
    "jPc": "K2c", "wV": "PT", "s0": "SZ", "fPc": "x2c", "hPc": "I2c",
    "FP": "HN", "vM": "xK", "uM": "wK", "Pg": "Wg", "LP": "IN",
}
V239_MOUNT = 'function A3d({overWallpaper:a=!1,className:b}={}){'
V239_GREETING = V239_MOUNT + 'var c=Xk().runtimeEnvironment.userCohort==="google",d=sI()?.homeGreetingMark'
V239_SYMBOLS = {
    "yo": "zo", "zRd": "A3d", "yRd": "z3d", "vYb": "F1b", "Chd": "Ltd",
    "xW": "YV", "jSd": "n4d", "Mj": "Sj", "IL": "YJ", "ztc": "UEc",
    "uNd": "a_d", "vNd": "b_d", "m5": "b5", "qNd": "PZd",
    "xYd": "qbe", "UP": "yO", "R0b": "u5b", "Q0b": "t5b", "VQd": "O2d",
    "ASd": "F4d", "DSd": "I4d", "ESd": "J4d", "Jwa": "jxa", "Xcb": "hfb",
    "Dea": "Cea", "Hea": "Gea", "Fea": "Eea", "dh": "gh", "Kd": "Id", "fda": "eda",
    "eLc": "VYc", "dLc": "UYc", "dm": "mm", "PJ": "ZH", "OJ": "YH",
    "cm": "lm", "Zl": "hm", "Gra": "Wra", "Fra": "Vra", "OD": "NB", "tp": "mp",
    "v_b": "S3b", "Or": "pr", "wP": "aO", "Tr": "ur", "Ur": "vr",
    "dCa": "kDa", "$o": "zxa", "Xl": "fm", "Mo": "No", "Hd": "Ed", "vf": "If", "xf": "Jf",
    "K2c": "Sed", "PT": "ZS", "SZ": "ZZ", "x2c": "h0c", "I2c": "Qed",
    "HN": "HM", "xK": "KI", "wK": "JI", "Wg": "$g", "IN": "IM",
}


def symbol_pattern(bindings):
    return re.compile(r"(?:(?<![\w$.])|(?<=\.\.\.))(?:" + "|".join(map(re.escape, bindings)) + r")(?![\w$])")


_V2352_SYMBOL = symbol_pattern(V2352_SYMBOLS)
_V236_SYMBOL = symbol_pattern(V236_SYMBOLS)
# Avoid matching identifiers within fixed CSS classes such as text-xl.
_V237_SYMBOL = re.compile(r"(?<!-)" + symbol_pattern(V237_SYMBOLS).pattern)
# Compose the two rename tables before scanning source. The old Date helper's
# minified name was "of" and the quota hook was "to". Neither spelling is
# a binding in the 2.36 templates, which use them as code and display text.
_V238_FROM_236 = {old: new for old, new in V238_SYMBOLS.items() if old not in ("of", "to")}
_V238_FROM_236.update({old: V238_SYMBOLS.get(mid, mid) for old, mid in V237_SYMBOLS.items()})
_V238_SYMBOL = re.compile(r"(?<!-)" + symbol_pattern(_V238_FROM_236).pattern)
_V239_SYMBOL = re.compile(r"(?<!-)" + symbol_pattern(V239_SYMBOLS).pattern)


def host_symbols(text: str, host_code: str) -> str:
    v239 = host_code.count(V239_GREETING) == 1
    v238 = v239 or host_code.count(V238_GREETING) == 1
    if v238 or host_code.count(V237_GREETING) == 1:
        original = _V236_SYMBOL.sub(lambda match: V236_SYMBOLS[match.group()], text)
        if v238:
            latest = _V238_SYMBOL.sub(lambda match: _V238_FROM_236[match.group()], original)
            return _V239_SYMBOL.sub(lambda match: V239_SYMBOLS[match.group()], latest) if v239 else latest
        return _V237_SYMBOL.sub(lambda match: V237_SYMBOLS[match.group()], original)
    if host_code.count(V236_GREETING) == 1:
        return _V236_SYMBOL.sub(lambda match: V236_SYMBOLS[match.group()], text)
    if host_code.count(V2352_GREETING) == 1:
        return _V2352_SYMBOL.sub(lambda match: V2352_SYMBOLS[match.group()], text)
    return text

_CONTRACTS = {
    "React and portals": (
        'var E=globalThis.React;', 'var hz=globalThis.ReactDOM;',
    ),
    "live and historical background tasks": (
        'function xea(a){var b=a?.stepIndex;if(b!==void 0)return a?.taskId||`step__${b}`}',
        'var Ng={selector:function(a){var b=new Map;for(var c of a?.backgroundTasks??[]){var d=c.taskSnapshot,f=xea(d);',
        'summary:d?.toolSummary||void 0,iconName:"progress_activity",isRunning:!0,stepIndex:d?.stepIndex',
        'summary:d.label||void 0,iconName:d.icon||"check_circle",isRunning:!1,stepIndex:zea(g.id)',
        'return[...c,...a]},equalityFn:zd}',
        'function ada(a){if(a.step.case==="runCommand")return a.step.value;if(a.step.case==="generic")',
    ),
    "run status and model metadata": (
        'K.CascadeRunStatus={UNSPECIFIED:0,IDLE:1,RUNNING:2,CANCELING:3,BUSY:4}',
        'K.CortexStepStatus={UNSPECIFIED:0,GENERATING:8,QUEUED:11,PENDING:1,RUNNING:2,WAITING:9,DONE:3',
        'function bhc(a,b,c=ahc(a?.trajectorySlice?.generatorMetadatasInSlice),d=!1){var f=c?.plannerConfig?.modelName;',
        'return{modelName:f,modelLabel:(b??a)?.label}',
        'var wl=(a,b,...c)=>{var d=b.selector,f=b.equalityFn,',
        'UJ=a=>{var b=(0,E.useContext)(TJ);if(!b)throw Error("useAgentStateProvider must be used within a TrajectoriesContextProvider")',
        'var vl=function(a=nl){var b=a===nl?Lqa:Kqa(a),c=(d,f={})=>{({equalityFn:f=',
        'aC=a=>a.userStatus,', 'vl(aC)?.cascadeModelConfigData?.clientModelConfigs',
        'nm=(a,b)=>a?.trajectorySummaries?.summaries?.[b]??a?.trajectorySummaries?.externalSummaries?.[b]',
    ),
    "direct assistants": (
        'zBb=a=>vl(b=>WD(b,a),hS)', 'var WD=(a,b)=>{if(!b||!a.trajectorySummaries?.indexes?.byParent?.[b])',
        'f=bE(a,b).map(g=>cE(g,c[g]))',
        'function H6a(a){var b=a.trajectoryMetadata?.subagentSpec',
        'return{subagentName:b?.typeName||"Subagent",toolSummary:b?.role||b?.typeName||a||""}',
        'conversationId:a,...H6a(b),status:Rl(b)?K.CortexStepStatus.RUNNING:K.CortexStepStatus.DONE',
        'killed:c,needsAttention:d!==void 0,firstWaitingStep:',
    ),
    "account quota": (
        'll=a=>a.authState?.current', 'function Hl(){var a=ud().core.cloudCodeService,',
        'if(!b||!a.retrieveUserQuotaSummary)return a;var c=a.retrieveUserQuotaSummary.bind(a);',
        'retrieveUserQuotaSummary?.(D)?.then(F=>{p(F.response?.groups||[])',
        'a.remaining.case==="remainingFraction"?a.remaining.value:void 0,c=a.resetTime?jf(a.resetTime):void 0',
        'function jf(a){return new Date(kf(a))}',
        'function kf(a){return Number(a.seconds)*1E3+Math.round(a.nanos/1E6)}',
    ),
    "file pane": (
        'function $Gc(){var a=xU(),b=d0(),c=WGc(),{canOpenUrlInPreview:d,openUrlInBrowserPane:f}',
        'case "fileView":if(typeof u.uri!=="string"||!u.uri||!YGc(u.keepOpen)||!YGc(u.background))return!1;v=q(u.targetConversationId);',
    ),
    "inline thought conversation": (
        'var QZ=()=>{var {cascadeContext:{state:{agentStateProvider:a}}}=yK();return wl(a,{selector:Hg})}',
        'function Hg(a){return a?.conversationId}', 'function $X(a){return a?.sourceTrajectoryStepInfo?.stepIndex??-1}',
    ),
}

_V236_WITNESSES = {
    'var Ng={selector:function(a){var b=new Map;for(var c of a?.backgroundTasks??[]){var d=c.taskSnapshot,f=xea(d);':
        'function Cea(a){var b=new Map;for(var c of a?.backgroundTasks??[]){var d=c.taskSnapshot,f=xea(d);',
    'return[...c,...a]},equalityFn:zd}':
        'return[...c,...a]}var Ng={selector:Cea,equalityFn:zd}',
    'retrieveUserQuotaSummary?.(D)?.then(F=>{p(F.response?.groups||[])':
        'let {response:g}=f(await d(a(c)));return{groups:g?.groups??[],description:g?.description,isInitialized:!0}',
    'case "fileView":if(typeof u.uri!=="string"||!u.uri||!YGc(u.keepOpen)||!YGc(u.background))return!1;v=q(u.targetConversationId);':
        'case "fileView":if(typeof t.uri!=="string"||!t.uri||!YGc(t.keepOpen)||!YGc(t.background))return!1;v=q(t.targetConversationId);',
}
_V238_WITNESSES = {
    'if(!b||!a.retrieveUserQuotaSummary)return a;var c=a.retrieveUserQuotaSummary.bind(a);':
        'function Jwa(a){var b=a.retrieveUserQuotaSummary?.bind(a),c=a.claimBankedQuotaReset?.bind(a);if(!b&&!c)return a;',
    'retrieveUserQuotaSummary?.(D)?.then(F=>{p(F.response?.groups||[])':
        'let {response:h}=g(await f(d===void 0?a(c):a(c,d)));return Xcb(h)',
    'case "fileView":if(typeof u.uri!=="string"||!u.uri||!YGc(u.keepOpen)||!YGc(u.background))return!1;v=q(u.targetConversationId);':
        'case "fileView":if(typeof v.uri!=="string"||!v.uri||!YGc(v.keepOpen)||!YGc(v.background))return!1;w=r(v.targetConversationId);',
}
_V239_WITNESSES = {
    'var vl=function(a=nl){var b=a===nl?Lqa:Kqa(a),c=(d,f={})=>{({equalityFn:f=':
        'lm=function(a=hm){var b=a===hm?Wra:Vra(a),c=(d,f={})=>{({equalityFn:f=',
    'var WD=(a,b)=>{if(!b||!a.trajectorySummaries?.indexes?.byParent?.[b])':
        'pDa=new WeakMap,pr=(a,b)=>{if(!b||!a.trajectorySummaries?.indexes?.byParent?.[b])',
    'f=bE(a,b).map(g=>cE(g,c[g]))': 'f||(f=ur(a,b).map(g=>vr(g,c[g])).sort(',
    'return{subagentName:b?.typeName||"Subagent",toolSummary:b?.role||b?.typeName||a||""}':
        'return{subagentName:c,toolSummary:b?.role||b?.typeName||a||""}',
    'case "fileView":if(typeof u.uri!=="string"||!u.uri||!YGc(u.keepOpen)||!YGc(u.background))return!1;v=q(u.targetConversationId);':
        'case "fileView":if(typeof v.uri!=="string"||!v.uri||!Qed(v.keepOpen)||!Qed(v.background))return!1;u=r(v.targetConversationId);',
}


def runtime235(source: str) -> str:
    """Bind ModelDesk's own JS identifiers to the 2.35 lexical scope."""
    return _SYMBOL.sub(lambda match: BINDINGS[match.group()], source)


def bind_runtime(source: str, host_code: str) -> str:
    v239 = host_code.count(V239_GREETING) == 1
    overrides = _V236_WITNESSES if v239 or any(host_code.count(w) == 1 for w in (V236_GREETING, V237_GREETING, V238_GREETING)) else {}
    if v239 or host_code.count(V238_GREETING) == 1:
        overrides = {**overrides, **_V238_WITNESSES}
    if v239:
        overrides = {**overrides, **_V239_WITNESSES}
    for group, witnesses in _CONTRACTS.items():
        for witness in witnesses:
            witness = host_symbols(overrides.get(witness, witness), host_code)
            if host_code.count(witness) != 1:
                raise ValueError(f"宿主数据接口已变化（{group}）：{witness[:75]}")
    return host_symbols(runtime235(source), host_code)
