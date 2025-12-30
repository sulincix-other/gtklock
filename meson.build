project('eta-lock','c')

subdir('po')

prefix = get_option('prefix')
bindir = prefix / 'bin'
appdir = prefix / 'share/pardus/eta'

icondir = get_option('prefix')/'share/icons/hicolor/scalable/apps'
desktopdir = get_option('prefix')/'share/applications'

install_data('data/eta-lock.svg', install_dir : icondir)
install_data('data/eta-lock.desktop', install_dir : desktopdir)

install_subdir('eta-lock', install_dir: appdir)
install_data('eta-lock.py', install_dir : bindir, rename: 'eta-lock')

# pam helper
deps = [
    dependency('pam')
]

executable('eta-lock-helper', ['eta-lock/helper.c'], dependencies: deps)
