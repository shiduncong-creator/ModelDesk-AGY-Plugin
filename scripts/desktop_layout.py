"""Bind ModelDesk's first-party UI components at verified Antigravity desktop layout slots."""

import json
from pathlib import Path

if __package__:
    from .desktop_runtime235 import (
        V2352_GREETING, V236_GREETING, V236_MOUNT, V237_GREETING, V237_MOUNT,
        V238_GREETING, V238_MOUNT, V239_GREETING, V239_MOUNT, bind_runtime, host_symbols,
    )
    from .desktop_thoughts import integrate_thoughts
else:
    from desktop_runtime235 import (
        V2352_GREETING, V236_GREETING, V236_MOUNT, V237_GREETING, V237_MOUNT,
        V238_GREETING, V238_MOUNT, V239_GREETING, V239_MOUNT, bind_runtime, host_symbols,
    )
    from desktop_thoughts import integrate_thoughts


def replace_one(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"桌面布局挂载点已变化，需要重新验证：{old[:60]}")
    return source.replace(old, new)


def locale_script(assets):
    locale = (assets / "locale.js").read_text()
    for name in ("settings", "chrome"):
        labels = json.loads((assets / f"{name}-zh.json").read_text())
        locale = replace_one(locale, f"/* MODELDESK_{name.upper()}_ZH */ {{}}", json.dumps(labels, ensure_ascii=False))
    return (assets / "greeting-zh.js").read_text() + "\n" + locale


def modern_layout(code):
    """Choose by a verified component shape so identical layouts survive version-only updates."""
    signatures = [
        'function wid(){var a=Nj().runtimeEnvironment.userCohort==="google",b=CJ()?.homeGreetingMark',
        'function iqd(){var a=Zj().runtimeEnvironment.userCohort==="google",b=uK()?.homeGreetingMark',
        V2352_GREETING,
        V236_GREETING,
        V237_GREETING,
        V238_GREETING,
        V239_GREETING,
    ]
    found = [index for index, signature in enumerate(signatures) if code.count(signature) == 1]
    if len(found) != 1:
        raise ValueError("无法识别 Antigravity 桌面布局，需要核对新版宿主挂载点")
    return found[0] != 0


def localized_host(code, modern, patch, *, current=False, v237=False, v238=False, v239=False):
    home = "hqd" if modern else "vid"
    value, args = ("d", "f,h") if current else ("b", "c,f")
    if v238:
        args = 'g?"":f,k'
    greeting = f'{value}={home}({args});'
    node = 'return E.createElement("div",{"data-testid":"home-greeting"'
    code = patch(code, greeting + node, greeting + f'{value}=window.ModelDeskChineseGreeting.home({value})??{value};'
                       + node.replace("home-greeting", "modeldesk-home-welcome"))
    # Localize display text while preserving the transcript and reply actions.
    formatter, value = ("KVc", "a") if modern else ("dTc", "b")
    memo = f'()=>{formatter}({value}),[{value}]'
    code = patch(code, memo, memo.replace(f'({value})', f'(window.ModelDeskChineseGreeting.chat({value})??{value})'))
    markdown = 'E.createElement(k,{stepIndex:a,animate:!h&&(c===K.CortexStepStatus.RUNNING||c===K.CortexStepStatus.GENERATING)},m)'
    code = patch(code, markdown, markdown.removesuffix(',m)') + ',window.ModelDeskChineseGreeting.chat(m)??m)')
    items = 'E.createElement(VWc,{items:y}))))' if modern else 'E.createElement(duc,{items:x}))))))),Z&&'
    value = 'y' if modern else 'x'
    if v239:
        items, value = 'E.createElement(VWc,{items:z}))))', 'z'
    code = patch(code, items, items.replace('items:'+value, f'items:modelDeskGreetingItems({value})'))
    row, editing, title, ref = ("NX", "fd", "gd", "Ab") if modern else ("xY", "xc", "Nb", "ac")
    if v239:
        editing, title, ref = "Jb", "yb", "Qa"
    elif v238:
        editing, title, ref = "yb", "$b", "Pb"
    elif v237:
        editing, title, ref = "qd", "je", "nb"
    elif current:
        editing, title, ref = "ed", "Bd", "tb"
    field = f'E.createElement({row},{{isEditing:{editing},editValue:{title},inputRef:{ref}'
    code = patch(code, field, field.replace('editValue:'+title, f'editValue:{editing}?{title}:window.ModelDeskLocale.conversationTitle({title})'))
    suggest = 'Lqd' if modern else 'Yid'
    prompt = f'function {suggest}(a,b){{var c=a.prompt||a.label;'
    code = patch(code, prompt, prompt.replace('a.prompt||a.label', 'window.ModelDeskLocale.chrome(a.prompt||a.label)'))
    setup_action = 't' if v239 else 'r' if v238 else 'q'
    setup = f'onClick:()=>{setup_action}("Set up my environment")'
    code = patch(code, setup, setup.replace('"Set up my environment"',
                                                'window.ModelDeskLocale.chrome("Set up my environment")'))
    code = patch(code, 'return a==="now"?"just now":`${a} ago`', 'return window.ModelDeskLocale.ago(a)')
    for label in ("New Conversation", "Toggle Overview Panel", "Search Conversations"):
        key = '"aria-label":' + json.dumps(label)
        if key not in code:
            raise ValueError(f"桌面布局缺少原生标签 {label}")
        code = code.replace(key, '"aria-label":window.ModelDeskLocale.chrome('+json.dumps(label)+')')
    class_names = 'jj' if modern else 'Yi'
    padding = 'l' if v239 else 'k' if v238 else 'h'
    settings = 'E.createElement("div",{className:d},E.createElement("div",{className:'+class_names+'('+padding+'?"p-4":"p-6"'
    code = patch(code, settings, settings.replace('{className:d}', '{"data-md-settings":"",className:d}'))
    project = 'O' if modern else 'R'
    if current:
        project = 'w'
    project_row = f'key:{project}.uri,text:{project}.name,onClick:'
    indexer = "ztc" if v238 else "Dic" if v237 else "ihc"
    project_menu = 'text:b??"Project",' + (f'veIndex:{indexer}("project"),' if current else '')
    automation_name = '`this ${' + ('z' if current else 'A') + '.lowercase}`'
    rename_project = 'spanClassName:"text-xl font-medium truncate",onDoubleClickSpan:' + ('T' if v239 else 'R' if v238 else 'N')
    if v239:
        project_row = '"data-testid":"project-header",["data-project-label"]:'
        code = patch(code, project_row, '"data-md-verbatim":"",' + project_row)
        project_menu = 'label:b??"Project",veIndex:ztc("project"),'
    else:
        code = patch(code, project_row, project_row.replace('onClick:', 'className:"md-user-label",onClick:'))
    for old, new in (
        (project_menu + 'onClick:', project_menu + 'className:"md-user-label",onClick:'),
        (rename_project, rename_project.replace('"text-xl', '"md-user-label text-xl')),
    ):
        code = patch(code, old, new)
    if v238:
        title, kind = ('O', 'D') if v239 else ('L', 'E')
        automation = 'F.createElement("strong",null,' + title + '||`this ${' + kind + '.lowercase}`)'
        code = replace_one(code, automation,
                           automation.replace('null,', '{"data-md-verbatim":'+title+'?"":void 0},', 1))
    else:
        code = patch(code, 'E.createElement("strong",null,H||' + automation_name + ')',
                           'E.createElement("strong",{"data-md-verbatim":H?"":void 0},H||' + automation_name + ')')
    # These virtual sidebar rows also render user-supplied conversation/project titles.
    # Translate only their fixed empty-state labels before handing them to the row.
    empty_labels = 'label:h==="pinned"?"No pinned conversations":\nh.startsWith("convgroup:")?"Drop to add to group":"No conversations yet"'
    code = patch(code, empty_labels, 'label:window.ModelDeskLocale.chrome('+empty_labels[len("label:"):]+')')
    archived = 'jb=H?`${gb} (Archived)`:gb,Yb=NL()' if modern else 'Ia=y?`${Pa} (Archived)`:Pa,Va=fL()'
    title = 'gb' if modern else 'Pa'
    if v239:
        archived, title = 'Gb=G?`${sb} (Archived)`:sb,ub=NL()', 'sb'
    elif v238:
        archived, title = 'ob=G?`${mb} (Archived)`:mb,ub=NL()', 'mb'
    elif v237:
        archived, title = 'eb=H?`${ob} (Archived)`:ob,Db=NL()', 'ob'
    elif current:
        archived, title = 'ob=H?`${kb} (Archived)`:kb,Qb=NL()', 'kb'
    translated = f'window.ModelDeskLocale.chrome({title})'
    code = patch(code, archived, archived.replace(title, translated).replace(" (Archived)", "（已归档）"))
    return code


def workshop_overview(code, modern, patch, symbols, *, current=False, v237=False, v238=False, v239=False):
    # The native "has content" probe opens Overview as soon as a task appears.
    # The workshop owns the default space; the title-bar button and keyboard
    # shortcut still update the shared per-conversation open state.
    state, toggle = ('O', 'r') if modern else ('R', 't')
    allowed, hovered = ('J', 'I') if current else ('I', 'J')
    if v238:
        allowed = 'H' if v239 else 'I'
        code = replace_one(code, f'O={allowed}&&q===!0||q!==!1&&(L||J)', 'O=q===!0')
        code = replace_one(code, f'O?(v(void 0),(L||q===!0)&&r(!1)):(L||{allowed})&&r(!0)',
                           'O?(v(void 0),r(!1)):r(!0)')
    else:
        code = patch(code, f'{state}={allowed}&&q===!0||q!==!1&&(M||{hovered})', state+'=q===!0')
        code = patch(code, f'{state}?(v(void 0),(M||q===!0)&&{toggle}(!1)):(M||{allowed})&&{toggle}(!0)',
                           f'{state}?(v(void 0),{toggle}(!1)):{toggle}(!0)')
    # Discard the old restored Overview flag at hydration, leaving the rest of
    # the pane/session restore path and any manual clicks in this window intact.
    code = patch(code, 'b.payload.overviewPanelOpen&&(a.overviewPanelOpen={...b.payload.overviewPanelOpen,...a.overviewPanelOpen});', '')

    # Use the native component props for fixed chrome. Task summaries, filenames,
    # server-defined section titles and third-party plugin labels remain verbatim.
    def chrome(text):
        return 'window.ModelDeskLocale.chrome(' + json.dumps(text) + ')'

    signature = ',layout:d="single",elevated:f=!1' if current else ''
    start = code.index(symbols('function ' + ('ymd' if modern else 'Sed') + '({cascadeId:a,panelScope:b,onOpened:c' + signature + '})'))
    end = code.index(symbols(';function ' + ('zmd' if modern else 'Ted') + '()'), start)
    rows = code[start:end]
    for text in ('Overview', 'Review', 'Files', 'Terminal', 'Plugins'):
        rows = patch(rows, 'label:' + json.dumps(text), 'label:' + chrome(text))
    code = code[:start] + rows + code[end:]
    breakpoint = 'D' if v239 else 'E' if v237 else 'D' if current else 'C' if modern else 'B'
    aria = f'"aria-label":{breakpoint}==="small"?"Overview":void 0'
    patch_aria = replace_one if v237 else patch
    code = patch_aria(code, aria, aria.replace('"Overview"', chrome('Overview')))
    for name, title in [('subagents', 'Subagents'), ('sideQuestions', 'Side Questions'), ('backgroundTasks', 'Background Tasks'),
                        ('goals', 'Goals'), ('documents', 'Documents'), ('artifacts', 'Artifacts'), ('links', 'Links'),
                        ('modifiedFiles', 'Modified Files'), ('uploads', 'Uploads')]:
        field = 'case ' + json.dumps(name) + ':return' if v239 else 'sectionId:' + json.dumps(name) + ',title:'
        if v239:
            code = replace_one(code, field + json.dumps(title), field + ' ' + chrome(title))
            continue
        code = patch(code, field + json.dumps(title), field + chrome(title))
    component = 'omd' if modern else 'Ied'
    if v239:
        section = 'kind:"client",id:b.id,title:b.title,defaultEnabled:b.defaultEnabled,Component:OYd[b.id]'
        code = replace_one(code, section, section.replace('title:b.title', 'title:window.ModelDeskLocale.chrome(b.title)'))
    else:
        section = f'kind:"client",...b,Component:{component}[b.id]'
        code = patch(code, section, section.replace('Component:', 'title:window.ModelDeskLocale.chrome(b.title),Component:'))
    for condition in (('z', 'q') if v239 else ('z', 'r') if current else ('w', 'n')):
        branch = condition + '?"See less":"See all"'
        code = patch(code, branch, 'window.ModelDeskLocale.chrome(' + branch + ')')
    start = code.index(symbols('function ' + ('umd' if modern else 'Oed') + '({enabledSections:'))
    end = code.index(symbols(';function ' + ('vmd' if modern else 'Ped') + '('), start)
    if '"Customize Sections"' not in code[start:end]:
        raise ValueError("缺少原生概览分区设置标签")
    settings = code[start:end].replace('"Customize Sections"', chrome('Customize Sections'))
    code = code[:start] + settings + code[end:]

    # Running-count strings are built outside the panel and are also used by the
    # inline activity summary and sidebar. Translate them at their typed source.
    count, has_subagents = ('B', 'C') if modern else ('C', 'B')
    running = '`${COUNT} ${HAS&&D?"subagents/tasks":HAS?f>1?"subagents":"subagent":p>1?"tasks":"task"} running`'
    localized = '`${COUNT} ${HAS&&D?"个子代理和后台任务":HAS?"个子代理":"个后台任务"}正在运行`'
    if v239:
        running, localized = running.replace('&&D', '&&E'), localized.replace('&&D', '&&E')
    patch_counter = replace_one if v239 else patch
    code = patch_counter(code, running.replace('COUNT', count).replace('HAS', has_subagents),
                               localized.replace('COUNT', count).replace('HAS', has_subagents))
    code = patch(code, '`${d} ${d>1?"subagents":"subagent"} blocked`', '`${d} 个子代理受阻`')
    code = patch(code, 'A.push(`${d} blocked`)', 'A.push(`${d} 项受阻`)')
    working = 't' if current else 'u'
    if v239:
        status = 'C=t?"Action required":x===M.CascadeRunStatus.CANCELING?"Canceling":u?"Working":y?`${C} task${C===1?"":"s"} running`:z?"Unread":null'
        code = replace_one(code, status, 'C=t?"需要处理":x===M.CascadeRunStatus.CANCELING?"正在取消":u?"处理中":y?`${C} 个后台任务正在运行`:z?"未读":null')
    else:
        code = patch(code, 'A=q?"Action required":v===K.CascadeRunStatus.CANCELING?"Canceling":'+working+'?"Working":w?`${A} task${A===1?"":"s"} running`:x?"Unread":null',
                           'A=q?"需要处理":v===K.CascadeRunStatus.CANCELING?"正在取消":'+working+'?"处理中":w?`${A} 个后台任务正在运行`:x?"未读":null')
    code = patch(code, '(c?"Compacting":b??"Working")', '(c?"正在压缩上下文":b??"处理中")')
    return code


def integrate(source, assets):
    host = source.decode("utf-8")
    modern = modern_layout(host)
    v239 = host.count(V239_GREETING) == 1
    v238 = v239 or host.count(V238_GREETING) == 1
    v237 = v238 or host.count(V237_GREETING) == 1
    current = v237 or host.count(V236_GREETING) == 1

    def symbols(text):
        return host_symbols(text, host)

    def patch(code, old, new):
        return replace_one(code, symbols(old), symbols(new))

    greeting_component = 'iqd' if modern else 'wid'
    mounting_point = V239_MOUNT if v239 else V238_MOUNT if v238 else V237_MOUNT if v237 else V236_MOUNT if current else f'function {greeting_component}(){{'
    slots = (assets / "native-activity.js").read_text() + "\n" + (assets / "native-slots.js").read_text()
    thoughts = (assets / "inline-thoughts.js").read_text()
    if modern:
        slots = bind_runtime(slots, host)
        thoughts = bind_runtime(thoughts, host)
    code = localized_host(host, modern, patch, current=current, v237=v237, v238=v238, v239=v239)
    code = integrate_thoughts(code, modern, patch, current=current, v237=v237, v239=v239)
    code = workshop_overview(code, modern, patch, symbols, current=current, v237=v237, v238=v238, v239=v239)

    # Give the standard reply and its native toolbar one frame. The quotable
    # reply, toolbar handlers and following turn markers keep their own nodes.
    reply = 'E.createElement("div",{"data-testid":"agent-response","data-quotable":"true"},'
    code = patch(code, reply, 'E.createElement("div",{"data-md-reply-card":""},' + reply)
    actions_end = ('isLatest:a.isLatest&&xa})),pa(ba),a.isLatest&&' if modern else
                   'isLatest:a.isLatest&&ua})),Da(pa),a.isLatest&&')
    if v239:
        actions_end = 'isLatest:a.isLatest&&wa})),qa(ka),a.isLatest&&'
    elif v238:
        actions_end = 'isLatest:a.isLatest&&Aa})),wa(ka),a.isLatest&&'
    elif v237:
        actions_end = 'isLatest:a.isLatest&&wa})),ya(ma),a.isLatest&&'
    elif current:
        actions_end = 'isLatest:a.isLatest&&ta})),wa(oa),a.isLatest&&'
    code = patch(code, actions_end, actions_end.replace('})),', '}))),', 1))

    mounting_point = symbols(mounting_point)
    code = replace_one(code, mounting_point, thoughts + "\n" + slots + "\n" + mounting_point)
    home = f'E.createElement({greeting_component},null)'
    if v238:
        home = f'E.createElement({greeting_component},{{overWallpaper:a,className:a&&\n!l?"mt-auto":void 0}})'
    elif v237:
        home = f'E.createElement({greeting_component},{{overWallpaper:a,\nclassName:a&&!m?"mt-auto":void 0}})'
    elif current:
        home = f'E.createElement({greeting_component},{{overWallpaper:a,className:a&&\n!m?"mt-auto":void 0}})'
    code = patch(code, home, f'E.createElement(E.Fragment,null,{home},E.createElement(ModelDeskNativeSurface,{{mode:"home"}}))')
    compact = 'd' if v239 else 'f' if current else 'c'
    mobile = '["data-sidebar-scroll-container"]:"true",className:`flex-1 min-h-0 overflow-y-auto flex flex-col relative ${'+compact+'?"pb-1":"pb-2"}`}'
    code = patch(code, mobile, mobile + ',E.createElement(ModelDeskNativeSurface,{mode:"home"})')

    # Keep the native scroll viewport and composer inside their own column.
    start = 'return E.createElement("div",{ref:f,tabIndex:-1,onKeyDown:b,className:Yi("w-full flex h-full min-h-0 flex-col items-center relative outline-none"'
    if modern:
        start = start.replace("className:Yi(", "className:jj(")
    if v237:
        start = start.replace("relative outline-none", "relative isolate outline-none")
    code = patch(code, start, 'return E.createElement("div",{"data-md-chat-shell":a??""},' + start.removeprefix("return "))
    end = '!m&&E.createElement(Xhd,{convoViewContainerRef:f,cascadeId:a??"conversation"}))'
    if modern:
        end = end.replace("!m&&", "!n&&").replace("Xhd", "Hpd")
    code = patch(code, end, end + ',E.createElement(ModelDeskNativeSurface,{key:a,mode:"chat",conversationId:a}))')

    # Keep Overview in its host React tree while docking the nonmodal variants
    # above the workshop. Sessions without a workshop keep the native placement.
    host_component, context = ('rwd', 'D4') if modern else ('uod', 'S2')
    overview = f"function {host_component}({{children:a}}){{var b=(0,E.useContext)({context}),c=b?.cascadeId,"
    code = patch(code, overview, overview +
                       "[mdSlot,setMdSlot]=E.useState(null),"
                       "mdOwner=E.useMemo(()=>({id:c,attach:setMdSlot}),[c]),"
                       "mdDock=modelDeskOverviewDock(mdSlot,c,b?.breakpoint),")
    visible, breakpoint = ('B', 'C') if modern else ('C', 'B')
    reserve = f'H={visible}&&{breakpoint}==="medium",I={visible}&&{breakpoint}===\n"large",J=b?.measuredFor===c'
    if v237:
        visible, breakpoint = 'D', 'E'
        reserve = ('J=E&&D==="medium",K=E&&D==="large";E=Xk()' if v239 else
                   'J=D&&E==="medium",K=D&&E==="large";D=Kk()' if v238 else
                   'I=D&&E==="medium",K=D&&E==="large";D=rk()')
        visible = 'E' if v239 else 'D'
        code = replace_one(code, reserve, reserve.replace(f'={visible}&&', f'={visible}&&!mdDock&&'))
    elif current:
        visible, breakpoint = 'C', 'D'
        reserve = 'J=C&&D==="medium",I=C&&D==="large",L=b?.measuredFor===c'
    if not v237:
        code = patch(code, reserve, reserve.replace(f'{visible}&&', f'{visible}&&!mdDock&&').replace('\n', ''))
    outer, inner = ('XXc', 'WXc') if modern else ('fDc', 'eDc')
    content = f"E.createElement({outer}.Provider,{{value:{visible}}},E.createElement({inner}.Provider,{{value:d}},a))"
    if v237:
        content = f"E.createElement({outer}.Provider,{{value:d}},E.createElement({inner}.Provider,{{value:k}},a))"
    code = patch(code, content, "E.createElement(ModelDeskOverviewDock.Provider,{value:mdOwner}," + content + ")")
    transition, phase, component = ('F', 'owd', 'ymd') if modern else ('G', 'rod', 'Sed')
    ref = 'M' if current else 'L'
    if current:
        transition = 'H'
    if v237:
        panel = ('H.mounted&&F.createElement("div",{ref:P,...mbe(H.phase),"data-testid":D===\n"small"' if v239 else
                 'I.mounted&&F.createElement("div",{ref:P,...tYd(I.phase),"data-testid":E===\n"small"' if v238 else
                 'J.mounted&&F.createElement("div",{ref:P,...zGd(J.phase),"data-testid":E===\n"small"')
        code = replace_one(code, panel, panel.replace(".mounted&&", ".mounted&&modelDeskPlaceOverview(mdDock,"))
    else:
        panel = f'{transition}.mounted&&E.createElement("div",{{ref:{ref},...{phase}({transition}.phase),"data-testid":{breakpoint}==="small"'
        code = patch(code, panel, panel.replace(".mounted&&", ".mounted&&modelDeskPlaceOverview(mdDock,"))
    end_panel = f'E.createElement({component},{{cascadeId:c,panelScope:h,onOpened:{breakpoint}==="small"?A:void 0}})))'
    if v237:
        end_panel = ('F.createElement(a_d,{cascadeId:c,panelScope:l,layout:f,elevated:D==="small",onOpened:D==="small"?C:void 0}))))' if v239 else
                     'F.createElement(uNd,{cascadeId:c,panelScope:l,layout:f,elevated:E==="small",onOpened:E==="small"?C:void 0}))))' if v238 else
                     'F.createElement(dwd,{cascadeId:c,panelScope:l,layout:f,elevated:E==="small",onOpened:E==="small"?C:void 0})))')
        code = replace_one(code, end_panel, end_panel + ")")
    elif current:
        end_panel = f'E.createElement({component},\n{{cascadeId:c,panelScope:k,layout:f,elevated:D==="small",onOpened:D==="small"?B:void 0}})))'
    if not v237:
        code = patch(code, end_panel, end_panel + ")")

    control = ('ref:c,"data-testid":"agent-input-box",className:"flex flex-col w-full shrink-0",style:a&&!d?Wgd:void 0}'
               if modern else 'ref:Wo,"data-testid":"agent-input-box",className:"flex flex-col w-full shrink-0",style:Ja?{paddingBottom:"max(0px, env(safe-area-inset-bottom))"}:void 0}')
    if v239:
        control = 'F.createElement(NIb,{ref:tm,testId:"agent-input-box"}'
        code = replace_one(code, control, control + ',F.createElement("div",{"data-md-usage":""})')
    else:
        code = patch(code, control, control + ',E.createElement("div",{"data-md-usage":""})')
    # Remove this one legacy plugin navigation entry before section counts are calculated.
    entries = 'a?Vqd([...b.map(Yqd),...c.map(Zqd)],d):[]' if modern else 'a?hjd([...b.map(kjd),...c.map(ljd)],d):[]'
    code = patch(code, entries, entries.replace(')],d)', ').filter(view=>view.key!=="mcp-app/modeldesk-workbench_modeldesk_workbench/open_workbench")],d)'))
    # The host evaluates Overview section definitions at module startup.
    # Register the dictionary before those definitions and keep the entry in strict mode.
    return ("'use strict';\n" + locale_script(assets) + "\n" + code).encode("utf-8")


def client_assets(assets):
    office = Path(assets).parent / "src/office"
    engine = ["sprites", "scene", "events", "motion"]
    scripts = [office / f"pixel-office-{part}.js" for part in engine] + [office / "pixel-office.js"]
    scripts += [assets / name for name in ("workshop.js", "insights.js", "native-layout.js")]
    styles = [assets / name for name in ("native-layout.css", "insights.css", "workshop.css")]
    return (b"\n;\n".join(p.read_bytes() for p in scripts), b"\n".join(p.read_bytes() for p in styles))
