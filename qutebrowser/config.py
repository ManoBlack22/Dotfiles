config.load_autoconfig()

config.bind(';t', 'hint userscript link translate')  # Traduz um link específico
config.bind(';T', 'hint userscript all translate --text')  # Traduz texto selecionado em links
config.bind('<Ctrl+T>', 'spawn --userscript translate')  # Traduz a página inteira
config.bind('<Ctrl+Shift+T>', 'spawn --userscript translate --text')  # Traduz texto selecionado

#idioma preferido
c.content.headers.accept_language = "pt-BR,pt;0.9,en-US;q=0.8,en;q=0.7"

#Forçar modo escuro em sites
c.colors.webpage.darkmode.enabled = True

#Foçar que imagens não sejam invertidas
c.colors.webpage.darkmode.policy.images = "never"


c.content.blocking.enabled = True
c.content.blocking.method = 'adblock'
c.content.blocking.adblock.lists = [
    # EasyList (anúncios gerais)
    "https://easylist.to/easylist/easylist.txt",

    # EasyPrivacy (rastreamento)
    "https://easylist.to/easylist/easyprivacy.txt",

    # Fanboy annoyances (popups, social, cookies)
    "https://secure.fanboy.co.nz/fanboy-annoyance.txt",

    # uBlock base filters (bugfixes, correções)
    "https://ublockorigin.github.io/uAssets/filters/filters.txt",

    # Extras opcionais
    "https://ublockorigin.github.io/uAssets/filters/badware.txt",
    "https://ublockorigin.github.io/uAssets/filters/unbreak.txt"
]
