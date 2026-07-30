
######################################
#         The Python Class           #
######################################

# this should go in a separate .rpy

init python:
    class Achievement():
        def __init__(self, flag, title, desc, hint):
            self.flag = flag
            self.title = title
            self.desc = desc
            self.hint = hint
    