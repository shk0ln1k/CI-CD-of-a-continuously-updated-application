.PHONY: up down logs build ps health

up:
	docker-compose up -d

down:
	docker-compose down -v

logs:
	docker-compose logs -f

build:
	docker-compose build

ps:
	docker-compose ps

health:
	@echo "== Health Status =="
	@docker-compose ps --format json | jq -r '.[] | "\(.Service): \(.Health)"' || docker-compose ps