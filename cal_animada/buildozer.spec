[app]

title = Calculadora Animada
package.name = calculadoraanimada
package.domain = io.github.anocoronelctrl
source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas
version = 1.0.0
requirements = python3==3.14.2,hostpython3==3.14.2,kivy==2.3.2,charset-normalizer==3.3.2
p4a.local_recipes = p4a-recipes
orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
