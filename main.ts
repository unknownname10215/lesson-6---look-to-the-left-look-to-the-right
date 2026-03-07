input.onButtonPressed(Button.A, function () {
    rekabit.setServoPosition(ServoChannel.S1, 45)
    basic.showLeds(`
        . . . . .
        # . # . .
        . . . . .
        # . . . #
        . # # # .
        `)
})
input.onButtonPressed(Button.AB, function () {
    rekabit.setServoPosition(ServoChannel.S1, 90)
    basic.showIcon(IconNames.Happy)
})
input.onButtonPressed(Button.B, function () {
    rekabit.setServoPosition(ServoChannel.S1, 135)
    basic.showLeds(`
        . . . . .
        . . # . #
        . . . . .
        # . . . #
        . # # # .
        `)
})
rekabit.setServoPosition(ServoChannel.S1, 90)
basic.showIcon(IconNames.Happy)
