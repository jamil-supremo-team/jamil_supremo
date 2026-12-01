#include <stdint.h>
#include <stdbool.h>
#include <string.h>
#include <stdlib.h>

#include "inc/hw_memmap.h"
#include "inc/hw_types.h"
#include "driverlib/sysctl.h"
#include "driverlib/gpio.h"
#include "driverlib/uart.h"
#include "driverlib/pin_map.h"

#define RELOJ_HZ         120000000
#define BAUDRATE_UART    115200
#define MAX_LINEA        32

// Modos para LED y motor
#define LED_APAGADO      0
#define LED_ENCENDIDO    1
#define LED_PARPADEO     2

#define MOTOR_DETENIDO   0
#define MOTOR_ADELANTE   1
#define MOTOR_REVERSA    2

// Estado actual del sistema
static uint8_t estado_led = LED_APAGADO;
static uint8_t estado_motor = MOTOR_DETENIDO;
static char buffer_rx[MAX_LINEA];
static uint8_t idx_rx = 0;

void Timer0AIntHandler(void) {}
void Timer1AIntHandler(void) {}
void GPIOJIntHandler(void) {}

static void init_sistema_y_uart(void) {
    SysCtlClockFreqSet(
        (SYSCTL_XTAL_25MHZ | SYSCTL_OSC_MAIN | SYSCTL_USE_PLL | SYSCTL_CFG_VCO_480),
        RELOJ_HZ
    );

    SysCtlPeripheralEnable(SYSCTL_PERIPH_UART0);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOA);
    while (!SysCtlPeripheralReady(SYSCTL_PERIPH_UART0)) {}
    while (!SysCtlPeripheralReady(SYSCTL_PERIPH_GPIOA)) {}

    GPIOPinConfigure(GPIO_PA0_U0RX);
    GPIOPinConfigure(GPIO_PA1_U0TX);
    GPIOPinTypeUART(GPIO_PORTA_BASE, GPIO_PIN_0 | GPIO_PIN_1);

    UARTConfigSetExpClk(
        UART0_BASE,
        RELOJ_HZ,
        BAUDRATE_UART,
        (UART_CONFIG_WLEN_8 | UART_CONFIG_STOP_ONE | UART_CONFIG_PAR_NONE)
    );
}

static void init_led(void) {
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPION);
    while (!SysCtlPeripheralReady(SYSCTL_PERIPH_GPION)) {}
    GPIOPinTypeGPIOOutput(GPIO_PORTN_BASE, GPIO_PIN_0);
    GPIOPinWrite(GPIO_PORTN_BASE, GPIO_PIN_0, 0);
}

static void actualizar_led(uint32_t *contador_parpadeo) {
    if (estado_led == LED_ENCENDIDO) {
        *contador_parpadeo = 0;
        GPIOPinWrite(GPIO_PORTN_BASE, GPIO_PIN_0, GPIO_PIN_0);
    } else if (estado_led == LED_APAGADO) {
        *contador_parpadeo = 0;
        GPIOPinWrite(GPIO_PORTN_BASE, GPIO_PIN_0, 0);
    } else {
        // Parpadeo sencillo por ciclos del bucle principal
        (*contador_parpadeo)++;
        if (*contador_parpadeo >= 2000000) {
            *contador_parpadeo = 0;
            uint8_t actual = GPIOPinRead(GPIO_PORTN_BASE, GPIO_PIN_0);
            GPIOPinWrite(GPIO_PORTN_BASE, GPIO_PIN_0, actual ^ GPIO_PIN_0);
        }
    }
}

static void init_motor(void) {
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOF);
    while (!SysCtlPeripheralReady(SYSCTL_PERIPH_GPIOF)) {}
    GPIOPinTypeGPIOOutput(GPIO_PORTF_BASE, GPIO_PIN_0 | GPIO_PIN_1);
    GPIOPinWrite(GPIO_PORTF_BASE, GPIO_PIN_0 | GPIO_PIN_1, 0);
}

static void aplicar_estado_motor(void) {
    if (estado_motor == MOTOR_ADELANTE) {
        GPIOPinWrite(GPIO_PORTF_BASE, GPIO_PIN_0 | GPIO_PIN_1, GPIO_PIN_0);
    } else if (estado_motor == MOTOR_REVERSA) {
        GPIOPinWrite(GPIO_PORTF_BASE, GPIO_PIN_0 | GPIO_PIN_1, GPIO_PIN_1);
    } else {
        GPIOPinWrite(GPIO_PORTF_BASE, GPIO_PIN_0 | GPIO_PIN_1, 0);
    }
}

static void aplicar_prediccion(int digito) {
    if (digito == 2) {
        estado_led = LED_ENCENDIDO;
        estado_motor = MOTOR_ADELANTE;
    } else if (digito == 9) {
        estado_led = LED_PARPADEO;
        estado_motor = MOTOR_REVERSA;
    } else if (digito == 3) {
        estado_led = LED_APAGADO;
        estado_motor = MOTOR_DETENIDO;
    } else {
        estado_led = LED_APAGADO;
        estado_motor = MOTOR_DETENIDO;
    }

    aplicar_estado_motor();
}

static void procesar_linea(char *linea) {
    if (strncmp(linea, "PRED:", 5) == 0) {
        int digito = atoi(linea + 5);
        aplicar_prediccion(digito);
    } else if (linea[0] >= '0' && linea[0] <= '9' && linea[1] == '\0') {
        aplicar_prediccion(linea[0] - '0');
    }
}

static void leer_uart(void) {
    while (UARTCharsAvail(UART0_BASE)) {
        char c = (char)UARTCharGetNonBlocking(UART0_BASE);
        if (c == '\n' || c == '\r') {
            if (idx_rx > 0) {
                buffer_rx[idx_rx] = '\0';
                procesar_linea(buffer_rx);
                idx_rx = 0;
            }
        } else if (idx_rx < (MAX_LINEA - 1)) {
            buffer_rx[idx_rx++] = c;
        }
    }
}

int main(void) {
    uint32_t contador_parpadeo = 0;

    init_sistema_y_uart();
    init_led();
    init_motor();

    while (1) {
        leer_uart();
        actualizar_led(&contador_parpadeo);
    }
}