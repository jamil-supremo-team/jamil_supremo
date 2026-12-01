#include <stdint.h>
#include <stdbool.h>
#include "inc/hw_memmap.h"
#include "driverlib/sysctl.h"
#include "driverlib/gpio.h"
#include "driverlib/uart.h"
#include "driverlib/pwm.h"
#include "driverlib/pin_map.h"

#define M_IZQ_ADELANTE  GPIO_PIN_0
#define M_IZQ_ATRAS     GPIO_PIN_1
#define M_DER_ADELANTE  GPIO_PIN_2
#define M_DER_ATRAS     GPIO_PIN_3
#define TODOS_MOTORES   (M_IZQ_ADELANTE | M_IZQ_ATRAS | M_DER_ADELANTE | M_DER_ATRAS)

#define LED_1           GPIO_PIN_1
#define LED_2           GPIO_PIN_2
#define AMBOS_LEDS      (LED_1 | LED_2)

uint32_t pwm_period;

void set_velocidad(uint32_t porcentaje) {
    uint32_t duty = (pwm_period * porcentaje) / 100;
    if (duty == 0) duty = 1;
    PWMPulseWidthSet(PWM0_BASE, PWM_OUT_0, duty);
    PWMPulseWidthSet(PWM0_BASE, PWM_OUT_1, duty);
}

int main(void) {
    SysCtlClockSet(SYSCTL_SYSDIV_4 | SYSCTL_USE_PLL | SYSCTL_OSC_MAIN | SYSCTL_XTAL_16MHZ);
    SysCtlPWMClockSet(SYSCTL_PWMDIV_64);

    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOA);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOB);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOF);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_UART0);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_PWM0);

    GPIOPinTypeGPIOOutput(GPIO_PORTB_BASE, TODOS_MOTORES);
    GPIOPinTypeGPIOOutput(GPIO_PORTF_BASE, AMBOS_LEDS);

    GPIOPinConfigure(GPIO_PA0_U0RX);
    GPIOPinConfigure(GPIO_PA1_U0TX);
    GPIOPinTypeUART(GPIO_PORTA_BASE, GPIO_PIN_0 | GPIO_PIN_1);
    UARTConfigSetExpClk(UART0_BASE, SysCtlClockGet(), 9600,
                        (UART_CONFIG_WLEN_8 | UART_CONFIG_STOP_ONE | UART_CONFIG_PAR_NONE));

    GPIOPinConfigure(GPIO_PB6_M0PWM0);
    GPIOPinConfigure(GPIO_PB7_M0PWM1);
    GPIOPinTypePWM(GPIO_PORTB_BASE, GPIO_PIN_6 | GPIO_PIN_7);

    pwm_period = (SysCtlClockGet() / 64) / 1000;
    PWMGenConfigure(PWM0_BASE, PWM_GEN_0, PWM_GEN_MODE_DOWN | PWM_GEN_MODE_NO_SYNC);
    PWMGenPeriodSet(PWM0_BASE, PWM_GEN_0, pwm_period);
    PWMOutputState(PWM0_BASE, PWM_OUT_0_BIT | PWM_OUT_1_BIT, true);
    PWMGenEnable(PWM0_BASE, PWM_GEN_0);

    char cmd = 'S';
    uint8_t led_state = 0;

    while (1) {
        if (UARTCharsAvail(UART0_BASE)) {
            cmd = UARTCharGet(UART0_BASE);
        }

        if (cmd == 'M') {
            GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, 0);
            led_state ^= AMBOS_LEDS;
            GPIOPinWrite(GPIO_PORTF_BASE, AMBOS_LEDS, led_state);
            SysCtlDelay(SysCtlClockGet() / 12);
        } else {
            GPIOPinWrite(GPIO_PORTF_BASE, AMBOS_LEDS, 0);
            if (cmd == 'F') {
                set_velocidad(80);
                GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, M_IZQ_ADELANTE | M_DER_ADELANTE);
            } else if (cmd == 'L') {
                set_velocidad(70);
                GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, M_DER_ADELANTE);
            } else if (cmd == 'R') {
                set_velocidad(70);
                GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, M_IZQ_ADELANTE);
            } else if (cmd == 'T') {
                set_velocidad(35);
                GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, M_IZQ_ATRAS | M_DER_ADELANTE);
            } else {
                GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, 0);
            }
        }
    }
}