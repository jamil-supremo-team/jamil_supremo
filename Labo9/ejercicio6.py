#Para que el robot busque objetos por si mismo cuando no ve nada, 
# se programa un estado de búsqueda donde gira sobre su propio eje en pasos cortos 
# (gira un poco, se detiene un segundo para que la cámara analice
#  la escena sin desenfoque y vuelve a girar) mientras usa detección 
# de color (HSV) o contornos; en cuanto un objeto entra en el campo de visión 
# de la camara, el sistema interrumpe el giro y 
# pasa automaticamente al modo de seguimiento para avanzar hacia el