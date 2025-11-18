# Entrenador de Memoria

Aplicación web para entrenar tu memoria con dos ejercicios diarios:
1. **Memorizar números**: Genera un número aleatorio y verifica tu memoria
2. **Memorizar matrices**: Visualiza y recuerda posiciones en una matriz

## Usar Localmente

### Requisitos
- Python 3.8 o superior

### Instalación

1. Instala las dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecuta la aplicación:
```bash
streamlit run memory_trainer.py
```

3. Se abrirá automáticamente en tu navegador (generalmente en http://localhost:8501)

## Desplegar en Streamlit Cloud (GRATIS)

### Paso 1: Sube el código a GitHub

1. Crea una cuenta en GitHub (si no tienes)
2. Crea un nuevo repositorio (público)
3. Sube estos archivos:
   - `memory_trainer.py`
   - `requirements.txt`
   - `README.md`

### Paso 2: Despliega en Streamlit Cloud

1. Ve a [share.streamlit.io](https://share.streamlit.io)
2. Conecta tu cuenta de GitHub
3. Selecciona tu repositorio
4. Elige el archivo principal: `memory_trainer.py`
5. Click en "Deploy"

¡Listo! Tu app estará disponible en una URL pública y podrás usarla desde cualquier dispositivo.

## Uso Recomendado

1. **Por la mañana**: Genera tu número y matriz del día
2. **Una hora después**: Primera verificación (opcional)
3. **Al final del día**: Verificación final

## Tips

- Empieza con 5 dígitos y matriz 4x4 con 5 casillas
- Aumenta dificultad gradualmente según tu progreso
- Usa las alarmas de tu celular para recordar verificar

## Próximas versiones

- [ ] Historial de resultados
- [ ] Gráficas de progreso
- [ ] Dificultad automática
- [ ] Colores en matrices
- [ ] Sistema de rachas (streaks)
