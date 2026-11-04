[app]

# (str) Title of your application
title = {project_desc}

# (str) Package name
package.name = {project_name}

# (str) Package domain (needed for android/ios packaging)
package.domain = org.test

# (str) Source code where the main.py live
source.dir = .

# (list) source file extensions to exclude, don't exclude .spec to include buildozer.spec into package (for ae.base)
source.exclude_exts = locked, log, md

# (list) List of directory to exclude (let empty to not exclude anything)
# ae: only works for directories in the project root folder (__pycache__ is included for ae sub-dir)
source.exclude_dirs = bin, docs, htmlcov, mypy_report, tests

# (list) List of exclusions using pattern matching
source.exclude_patterns = __pycache__/**, **/__pycache__/**, build_log.txt, CONTRIBUTING.rst, *requirements*.txt
# ae: change with constants 'ae_updater_copies'/'ae_updater_over_copies'/'ae_updater_moves'/'ae_updater_over_moves'
source.include_patterns = ae_updater_*/**/*

# (str) Application versioning (method 2)
version.regex = __version__ = ['"](.*)['"]
version.filename = %(source.dir)s/main.py

# (list) Application requirements
# added filetype package needed by Kivy 2.3.1 but not to receipt (can be removed in kivy version >= 2.3.2)
requirements = android, hostpython3==3.9.6, python3==3.9.6, filetype, kivy==2.3.1, plyer,
    pypng, typing_extensions, qrcode, kivy_garden.qrcode,
    cachetools, chardet, credentials, google, google-api-core, google-api-python-client, googleapis-common-protos,
    google-auth, google-auth-httplib2, google-auth-oauthlib, gspread, httplib2, idna, oauth2, oauth2client,
    oauthlib, openssl, proto-plus, protobuf, pyasn1, pyasn1-modules, pyopenssl, pyparsing, requests, requests_oauthlib,
    rsa, urllib3, uritemplate,
    ae.base, ae.files, ae.paths, ae.deep, ae.dynamicod, ae.i18n, ae.updater, ae.core, ae.literal, ae.cloud_storage,
    ae.console, ae.gui, ae.kivy_auto_width, ae.kivy_dyn_chi, ae.kivy_relief_canvas,
    ae.kivy, ae.kivy_glsl, ae.kivy_user_prefs, ae.kivy_file_chooser, ae.kivy_iterable_displayer,
    ae.kivy_qr_displayer, ae.sideloading_server, ae.kivy_sideloading, ae.lisz_app_data, ae.oaio_model, ae.oaio_client

# (str) pre-splash-screen shown at app startup
presplash.filename = %(source.dir)s/img/app_icon.jpg

# (str) Icon of the application
icon.filename = %(source.dir)s/img/app_icon.jpg

orientation = portrait, landscape, portrait-reverse, landscape-reverse

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT2_TO_PY

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
# android.api >= 33 use one or more of READ_MEDIA_AUDIO, READ_MEDIA_IMAGES, READ_MEDIA_VIDEO
android.permissions = INTERNET, MANAGE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE,
    READ_MEDIA_AUDIO, READ_MEDIA_IMAGES, READ_MEDIA_VIDEO, READ_PHONE_STATE,
    VIBRATE, WAKE_LOCK, WRITE_EXTERNAL_STORAGE
android.accept_sdk_license = True

# (str) The Android archs to build for, choices: arm64-v8a, x86, x86_64
# ae: armeabi-v7a will be deprecated after May 2026 because Google Playstore accepts only 16 KB memory page sizes
android.archs = armeabi-v8a

# (bool) enables Android auto backup feature (Android API >=23)
android.allow_backup = True


[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1

