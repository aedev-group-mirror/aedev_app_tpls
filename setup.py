# THIS FILE IS EXCLUSIVELY MAINTAINED by the project aedev.project_tpls v0.3.75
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
            'coverage-badge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'pytest-django',
            'typing',
            'types-setuptools',
        ],
        'docs': [],
        'tests': [
            'anybadge',
            'coverage-badge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'pytest-django',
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
            'templates/de_tpl_main.py',
            'templates/requirements.txt',
            'templates/de_tpl_buildozer.spec',
            'templates/main.kv',
            'templates/de_mtp_snd/filter_on.wav',
            'templates/de_mtp_snd/filter_off.wav',
            'templates/de_mtp_img/app_icon.png',
            'templates/de_mtp_img/access_right_x.png',
            'templates/de_mtp_img/access_right_C.png',
            'templates/de_mtp_img/open_userz_access.png',
            'templates/de_mtp_img/access_right_U.png',
            'templates/de_mtp_img/access_right_D.png',
            'templates/de_mtp_img/access_right_r.png',
            'templates/de_mtp_img/app_icon.jpg',
            'templates/de_mtp_img/light_1/app_icon.png',
            'templates/de_mtp_img/light_1/access_right_x.png',
            'templates/de_mtp_img/light_1/access_right_C.png',
            'templates/de_mtp_img/light_1/open_userz_access.png',
            'templates/de_mtp_img/light_1/access_right_U.png',
            'templates/de_mtp_img/light_1/access_right_D.png',
            'templates/de_mtp_img/light_1/access_right_r.png',
            'templates/de_mtp_ae_updater_moves/{project_name}.ini',
            'templates/de_mtp_ae_updater_moves/FStringEvalSuggestions.txt',
            'templates/de_mtp_loc/es/Msg.txt',
            'templates/de_mtp_loc/de/Msg.txt',
            'templates/de_mtp_loc/en/Msg.txt',
            'templates/main.kv',
        ],
    },
    'packages': [
        'aedev.app_tpls',
        'aedev.app_tpls.templates',
        'aedev.app_tpls.templates.de_mtp_snd',
        'aedev.app_tpls.templates.de_mtp_img',
        'aedev.app_tpls.templates.de_mtp_ae_updater_moves',
        'aedev.app_tpls.templates.de_mtp_loc',
        'aedev.app_tpls.templates.de_mtp_img.light_1',
        'aedev.app_tpls.templates.de_mtp_loc.es',
        'aedev.app_tpls.templates.de_mtp_loc.de',
        'aedev.app_tpls.templates.de_mtp_loc.en',
    ],
    'project_urls': {
        'Bug Tracker': 'https://gitlab.com/aedev-group/aedev_app_tpls/-/issues',
        'Documentation': 'https://aedev.readthedocs.io/en/latest/_autosummary/aedev.app_tpls.html',
        'Repository': 'https://gitlab.com/aedev-group/aedev_app_tpls',
        'Source': 'https://aedev.readthedocs.io/en/latest/_modules/aedev/app_tpls.html',
    },
    'python_requires': '>=3.12',
    'url': 'https://gitlab.com/aedev-group/aedev_app_tpls',
    'version': '0.3.19',
    'zip_safe': False,
}

if __name__ == "__main__":
    setuptools.setup(**setup_kwargs)
    pass
