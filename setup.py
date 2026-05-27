# THIS FILE IS EXCLUSIVELY MAINTAINED by the project aedev.project_tpls vlocal
""" setup of aedev namespace package portion app_tpls: aedev_app_tpls module main module. """
import sys
# noinspection PyUnresolvedReferences
import pathlib
# noinspection PyUnresolvedReferences
import setuptools


print("SetUp " + __name__ + ": " + sys.executable + str(sys.argv) + f" {sys.path=}")

setup_kwargs = {
    'author': 'AndiEcker',
    'author_email': 'aecker2@gmail.com',
    'classifiers': [
        'Development Status :: 3 - Alpha',
        'Natural Language :: English',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.12',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Typing :: Typed',
    ],
    'description': 'aedev namespace package portion app_tpls: aedev_app_tpls module main module',
    'extras_require': {
        'dev': [
            'aedev_project_tpls',
            'aedev_aedev',
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'typing',
            'types-setuptools',
        ],
        'docs': [],
        'tests': [
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'typing',
            'types-setuptools',
        ],
    },
    'install_requires': [],
    'keywords': [
        'configuration',
        'development',
        'environment',
        'productivity',
    ],
    'license': 'GPL-3.0-or-later',
    'long_description': (pathlib.Path(__file__).parent / 'README.md').read_text(encoding='utf-8'),
    'long_description_content_type': 'text/markdown',
    'name': 'aedev_app_tpls',
    'package_data': {
        '': [
            'templates/fSt-main.py',
            'templates/fSt-buildozer.spec',
            'templates/requirements.txt',
            'templates/main.kv',
            'templates/MovPkg-ae_updater_moves/{project_name}.ini',
            'templates/MovPkg-ae_updater_moves/FStringEvalSuggestions.txt',
            'templates/MovPkg-snd/filter_on.wav',
            'templates/MovPkg-snd/filter_off.wav',
            'templates/MovPkg-img/app_icon.png',
            'templates/MovPkg-img/access_right_x.png',
            'templates/MovPkg-img/access_right_C.png',
            'templates/MovPkg-img/open_userz_access.png',
            'templates/MovPkg-img/access_right_U.png',
            'templates/MovPkg-img/access_right_D.png',
            'templates/MovPkg-img/access_right_r.png',
            'templates/MovPkg-img/app_icon.jpg',
            'templates/MovPkg-img/light_1/app_icon.png',
            'templates/MovPkg-img/light_1/access_right_x.png',
            'templates/MovPkg-img/light_1/access_right_C.png',
            'templates/MovPkg-img/light_1/open_userz_access.png',
            'templates/MovPkg-img/light_1/access_right_U.png',
            'templates/MovPkg-img/light_1/access_right_D.png',
            'templates/MovPkg-img/light_1/access_right_r.png',
            'templates/MovPkg-loc/es/Msg.txt',
            'templates/MovPkg-loc/de/Msg.txt',
            'templates/MovPkg-loc/en/Msg.txt',
            'templates/main.kv',
        ],
    },
    'packages': [
        'aedev.app_tpls',
        'aedev.app_tpls.templates',
        'aedev.app_tpls.templates.MovPkg-ae_updater_moves',
        'aedev.app_tpls.templates.MovPkg-snd',
        'aedev.app_tpls.templates.MovPkg-img',
        'aedev.app_tpls.templates.MovPkg-loc',
        'aedev.app_tpls.templates.MovPkg-img.light_1',
        'aedev.app_tpls.templates.MovPkg-loc.es',
        'aedev.app_tpls.templates.MovPkg-loc.de',
        'aedev.app_tpls.templates.MovPkg-loc.en',
    ],
    'project_urls': {
        'Bug Tracker': 'https://gitlab.com/aedev-group/aedev_app_tpls/-/issues',
        'Documentation': 'https://aedev.readthedocs.io/en/latest/_autosummary/aedev.app_tpls.html',
        'Repository': 'https://gitlab.com/aedev-group/aedev_app_tpls',
        'Source': 'https://aedev.readthedocs.io/en/latest/_modules/aedev/app_tpls.html',
    },
    'python_requires': '>=3.12',
    'url': 'https://gitlab.com/aedev-group/aedev_app_tpls',
    'version': '0.3.21',
    'zip_safe': False,
}

if __name__ == "__main__":
    setuptools.setup(**setup_kwargs)
    pass
