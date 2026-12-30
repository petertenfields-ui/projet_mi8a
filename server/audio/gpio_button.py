BUTTON_PIN = 17
def setup_button(on_press):
    '''Configure le bouton GPIO et lie son callback.'''
    try:
        from gpiozero import Button
        button = Button(BUTTON_PIN, pull_up = True, bounce_time =0.05)
    except Exception as err:
        print("bouton pas là", err)
        return None
    button.when_pressed = on_press
    print(f"bouton pret en GPIO{BUTTON_PIN}")
    return button
