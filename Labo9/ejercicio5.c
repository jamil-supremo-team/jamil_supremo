#include <stdint.h>
#include <stdbool.h>
#include "inc/hw_memmap.h"
#include "driverlib/sysctl.h"
#include "driverlib/gpio.h"
#include "driverlib/uart.h"
#include "driverlib/pin_map.h"


#define M_IZQ_ADELANTE  GPIO_PIN_0
#define M_IZQ_ATRAS     GPIO_PIN_1
#define M_DER_ADELANTE  GPIO_PIN_2
#define M_DER_ATRAS     GPIO_PIN_3
#define TODOS_MOTORES   (M_IZQ_ADELANTE | M_IZQ_ATRAS | M_DER_ADELANTE | M_DER_ATRAS)

void mover_robot(char cmd) {
    GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, 0); 

    switch (cmd) {
        case 'F': 
            GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, M_IZQ_ADELANTE | M_DER_ADELANTE);
            break;
        case 'L': 
            GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, M_DER_ADELANTE);
            break;
        case 'R': 
            GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, M_IZQ_ADELANTE);
            break;
        case 'S':
        default:
            GPIOPinWrite(GPIO_PORTB_BASE, TODOS_MOTORES, 0);
            break;
    }
}

int main(void) {
    
    SysCtlClockSet(SYSCTL_SYSDIV_4 | SYSCTL_USE_PLL | SYSCTL_OSC_MAIN | SYSCTL_XTAL_16MHZ);

    
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOA);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOB);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_UART0);

    
    GPIOPinTypeGPIOOutput(GPIO_PORTB_BASE, TODOS_MOTORES);

   
    GPIOPinConfigure(GPIO_PA0_U0RX);
    GPIOPinConfigure(GPIO_PA1_U0TX);
    GPIOPinTypeUART(GPIO_PORTA_BASE, GPIO_PIN_0 | GPIO_PIN_1);
    UARTConfigSetExpClk(UART0_BASE, SysCtlClockGet(), 9600,
                        (UART_CONFIG_WLEN_8 | UART_CONFIG_STOP_ONE | UART_CONFIG_PAR_NONE));

    while (1) {
        if (UARTCharsAvail(UART0_BASE)) {
            char comando = UARTCharGet(UART0_BASE);
            mover_robot(comando);
        }
    }
}