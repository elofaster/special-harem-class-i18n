
######################################
#         The Python Class           #
######################################

# this should go in a separate .rpy

init python:
    class Message():
        def __init__(self, character, text, image="", is_video=False, is_preview=False, is_typing=False):
            self.character = character
            self.text = text
            self.image = image
            self.is_video = is_video
            self.is_preview = is_preview
            self.is_typing = is_typing