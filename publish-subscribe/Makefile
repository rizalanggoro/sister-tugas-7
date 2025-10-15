docker-build-server:
	docker build -t rizalanggoro/sister-tugas-7-publish-subscribe-server -f Dockerfile.server .

docker-build-client:
	docker build -t rizalanggoro/sister-tugas-7-publish-subscribe-client -f Dockerfile.client .

docker-run-server:
	docker run --rm -it -p 12345:12345 rizalanggoro/sister-tugas-7-publish-subscribe-server

docker-run-client:
	docker run --rm -it -e ZMQ_HOST=host.docker.internal -e ZMQ_PORT=12345 rizalanggoro/sister-tugas-7-publish-subscribe-client

docker-push-server:
	docker push rizalanggoro/sister-tugas-7-publish-subscribe-server

docker-push-client:
	docker push rizalanggoro/sister-tugas-7-publish-subscribe-client