FROM python:3.12-slim

RUN useradd -m -u 1000 user
USER user
WORKDIR /home/user/app

COPY --chown=user . /home/user/app

ENV PORT=7860
ENV PYTHONIOENCODING=utf-8
EXPOSE 7860

CMD ["python", "app.py"]
