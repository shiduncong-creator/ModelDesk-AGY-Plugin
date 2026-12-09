"""Localize only the read-only body that the native thought disclosure renders."""


def integrate_thoughts(code, modern, replace_one, *, current=False, v237=False, v239=False):
    for duration in ("b", "r" if modern else "t", "S" if v237 else "R" if current else "Q"):
        seconds = '${Math.max(1,Number(' + duration + '.seconds))}'
        title = '`Thought for ' + seconds + 's`:"Thought Process"'
        if v239:
            space = '\n' if duration == 'b' else ''
            title = '"Thought for "+' + space + 'String(Math.max(1,Number('+duration+'.seconds)))+"s":"Thought Process"'
        code = replace_one(code, title, '`思考用时 ' + seconds + ' 秒`:"思考摘要"')
    parent = 'className:"cursor-edit group relative text-secondary-foreground pl-2"},'
    if modern:
        # 2.35 renders the markdown directly from the disclosure's thinking prop.
        original = 'E.createElement(g,{animate:m},a)' if v239 else 'E.createElement(g,{animate:m},\na)'
        display = 'E.createElement(ModelDeskInlineThought,{source:a,step:$X(c),markdown:g,animate:m})'
    else:
        original = 'E.createElement(g,{animate:t&&m},q)'
        display = 'E.createElement(ModelDeskInlineThought,{source:q,step:KY(c),markdown:g,animate:t&&m})'
    return replace_one(code, parent + original, parent + display)
