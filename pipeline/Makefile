docker-build-producer:
	docker build -t rizalanggoro/sister-tugas-7-pipeline-producer -f Dockerfile.producer .

docker-build-worker:
	docker build -t rizalanggoro/sister-tugas-7-pipeline-worker -f Dockerfile.worker .

docker-run-producer:
	docker run --rm -it -e NWORKERS=1 -p 12345:12345 rizalanggoro/sister-tugas-7-pipeline-producer

docker-run-worker:
	docker run --rm -it -e ZMQ_HOST=host.docker.internal -e ZMQ_PORT=12345 rizalanggoro/sister-tugas-7-pipeline-worker

docker-push-producer:
	docker push rizalanggoro/sister-tugas-7-pipeline-producer

docker-push-worker:
	docker push rizalanggoro/sister-tugas-7-pipeline-worker