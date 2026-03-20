# -*- coding: utf-8 -*-

from collections import namedtuple
import re

OnChangeResult = namedtuple('OnChangeResult', ['email', 'phone', 'is_valid'])


def on_change(current_input):
    """
    This method is called whenever the user types into a text field. It makes
    smart assumptions about whether or not a user is typing a phone number or
    an email address and returns an instance of OnChangeResult with the
    currently understood email and phone.
    If the input is a phone number, it should format the phone number as the
    user types. Phone numbers should be formatted with dashes, like so:
        781-555-1234
    If we're in doubt that something is a phone number or an email address, we
    assume it is an email address.
    You can see an example of this in action on:
        https://ambrook-ag.wl.r.appspot.com/
    at the very bottom of the page.
    Parameters
    ----------
    current_input : {string}
        The value the user entered into the text field.
    Returns
    -------
    A named tuple with three properties:
    - email: {string|None}
        The email address being typed, if we think the user is typing an email
        address, otherwise `None`.
    - phone: {string|None}
        The formatted phone number being typed, if we think the user is typing
        a phone number, otherwise `None`.
    - is_valid: {bool}
        `True` if the input is a complete phone or email address.
    """

    # TODO: Implement on_change

    phone_pattern = re.compile("^\d+$")
    email_pattern = re.compile("^.+@.+\..+$")
    phone = ""
    email = ""
    is_valid = False

    current_input = current_input.replace("-", "")

    if (phone_pattern.match(current_input)):
        # is this a phone number
        # only digits
        # 232323123
        phone = current_input
        email = None

        if len(phone) == 10:
            is_valid = True

        # 7815

        if len(current_input) >= 3:
            first_three_substring = current_input[0:3]
            phone = first_three_substring + "-"
            phone = phone + current_input[3:]

        if len(current_input) >= 6:
            first_three_substring = current_input[0:3]
            phone = first_three_substring + "-"
            
            second_three_substring = current_input[3:6]
            phone = phone + second_three_substring + "-"

            phone = phone + current_input[6:]
    else:
        email = current_input
        phone = None

        if email_pattern.match(current_input):
            is_valid = True


    # else is this a valid email address
    # ____ @ ______


    return OnChangeResult(
        email=email,
        phone=phone,
        is_valid=is_valid
    )


# ========================================================================= #
# ========================================================================= #
# ========================================================================= #

class Runner():
    """
    Our runner class, which is run when we type:
        $ python3 main.py
    """

    def __init__(self):
        self.state = ''

    def _update_and_log(self, result):
        """
        Helper function that logs to the console in color and updates our "state"
        """
        self.state = result.phone if result.email is None else result.email
        print(
            "\x1b[32m" if result.is_valid else "\x1b[31m",  # green or red
            "✔" if result.is_valid else "✘",
            "[phone]" if result.email is None else "[email]",
            self.state,
            "\x1b[0m"
        )

    def type_character(self, char):
        """Helper function that simulates typing a character."""
        result = on_change(self.state + char)
        self._update_and_log(result)

    def type_string(self, string):
        """Helper function that simulates typing multiple characters in a row."""
        for char in string:
            self.type_character(char)

    def backspace(self):
        """Helper function that simulates hitting the backspace key."""
        result = on_change(self.state[0:-1])
        self._update_and_log(result)

    def paste(self, clipboard):
        """Helper function that simulates pasting."""
        result = on_change(clipboard)
        self._update_and_log(result)

    def run(self):
        self.type_string("7815551234")
        self.backspace()
        self.backspace()
        self.paste("")
        self.type_string("dan@test.com")


if __name__ == '__main__':
    r = Runner()
    r.run()
