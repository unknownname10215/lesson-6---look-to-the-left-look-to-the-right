def on_button_pressed_a():
    rekabit.set_servo_position(ServoChannel.S1, 45)
    basic.show_leds("""
        . . . . .
                # . # . .
                . . . . .
                # . . . #
                . # # # .
    """)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    rekabit.set_servo_position(ServoChannel.S1, 90)
    basic.show_icon(IconNames.HAPPY)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    rekabit.set_servo_position(ServoChannel.S1, 135)
    basic.show_leds("""
        . . . . .
                . . # . #
                . . . . .
                # . . . #
                . # # # .
    """)
input.on_button_pressed(Button.B, on_button_pressed_b)

rekabit.set_servo_position(ServoChannel.S1, 90)
basic.show_icon(IconNames.HAPPY)