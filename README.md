# Gusanito Saber Pro Biofísica - Versión PRO

## Archivos
- `app.py`: aplicación principal en Streamlit.
- `questions.json`: banco editable de preguntas.
- `requirements.txt`: dependencias.
- `runtime.txt`: fija Python 3.11 para Streamlit Cloud.

## Ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Controles
- Computador: flechas del teclado o W-A-S-D.
- Celular/tablet: botones táctiles.
- La pregunta tiene 5 segundos de lectura antes de iniciar el movimiento.
- Si el gusanito choca, queda inactivo, come mal o se agota el tiempo, la pregunta vale cero.

## Subir a Streamlit Cloud
Sube todos los archivos al repositorio de GitHub y reinicia la app en Streamlit Cloud.
