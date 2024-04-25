# syntax docker/dockerfile:1

FROM continuumio/miniconda3:latest 
LABEL progect-name="kaggle-titanic"
LABEL version="2.0.0"
LABEL authors="Olena Budarahina"

ARG PORT=8888
ENV PORT=$PORT
WORKDIR /app
COPY . .

RUN conda install --channel conda-forge --yes --file ./environments/requirements.txt
RUN conda clean --all --yes


EXPOSE $PORT
ENTRYPOINT jupyter lab --port $PORT --no-browser --ip='*'  --allow-root