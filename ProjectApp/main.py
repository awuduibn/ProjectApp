[app]
# (str) Title of your application
title = Project

# (str) Package name
package.name = projectapp

# (str) Package domain (used for Android)
package.domain = org.yourschool

# (str) Source code where main.py is located
source.dir = .

# (str) Main .py file
source.main = main.py

# (str) Application versioning
version = 1.0

# (list) Application requirements
# (what Python packages to include in your app)
requirements = python3,kivy

# (str) Supported orientation (landscape, portrait or all)
orientation = portrait

# (bool) Indicate if the application should be fullscreen
fullscreen = 1

# (str) Icon of the application (optional)
# icon.filename = %(source.dir)s/data/icon.png

[buildozer]
# (str) Log level (0 = quiet, 2 = verbose, 1 = normal)
log_level = 2

# (bool) If True, then log to the console as well
log_console = True
