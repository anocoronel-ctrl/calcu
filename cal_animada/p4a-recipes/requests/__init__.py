from pythonforandroid.recipe import PythonRecipe


class RequestsRecipe(PythonRecipe):
    version = "2.31.0"
    url = (
        "https://files.pythonhosted.org/packages/9d/be/"
        "10918a2eac4ae9f02f6cfe6414b7a155ccd8f7f9d4380d62fd5b955065c3/"
        "requests-{version}.tar.gz"
    )
    sha256sum = "942c5a758f98d790eaed1a29cb6eefc7ffb0d1cf7af05c3d2791656dbd6ad1e1"
    site_packages_name = "requests"


recipe = RequestsRecipe()
