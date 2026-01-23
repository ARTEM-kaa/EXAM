Build and start containers:
```bash
docker-compose up --build
docker compose down -v

# Остановить все контейнеры
docker stop $(docker ps -aq)

# Удалить все контейнеры
docker rm $(docker ps -aq)
```

Посмотреть порт в настройках постгреса:
```
# Файл конфигурации:
sudo nano /etc/postgresql/*/main/postgresql.conf

# Найдите строку:
port = 5432  # ← Можно изменить на любой свободный порт

Запущена ли БД? sudo systemctl status postgresql

Слушает ли порт? sudo ss -tlnp | grep :5432

Можно ли подключиться напрямую? psql -h localhost -p 5432

Есть ли логи ошибок? sudo journalctl -u postgresql -f
```

```
  SECRET_KEY=your-secret-key
  DEBUG=False
  ALLOWED_HOSTS=*
  DB_NAME=students_db
  DB_USER=postgres
  DB_PASSWORD=postgres
  DB_HOST=db
  DB_PORT=5432
```

```bash
python -m venv venv
source venv/bin/activate

django-admin startproject exam .
python manage.py startapp myapp

docker-compose exec web python manage.py test
docker-compose exec web ruff check .
docker compose exec web python3 manage.py createsuperuser
```

```bash
docker-compose exec web python manage.py shell

from myapp.models import LatencyHistogram
from django.db.models import Avg, Min, Max, Count

for latency in LatencyHistogram.objects.all().order_by('-timestamp')[:20]:
    print(f"{latency.endpoint:30} | {latency.latency_ms:8.2f}ms | {latency.timestamp}")

from myapp.models import RequestCounter

for counter in RequestCounter.objects.all():
    print(f"{counter.counter_type}: {counter.count}")
```

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
http://127.0.0.1/
```

```bash
# Для запуска этого файла:
sudo bash setup-docker.sh
# или
chmod +x setup-docker.sh
sudo ./setup-docker.sh


#!/bin/bash
# setup-docker.sh - Настройка Docker для работы без sudo
# Работает в WSL2 и Linux

set -e

echo "🔧 Настройка Docker для работы без sudo..."
echo ""

# Проверяем, запущен ли скрипт с sudo (для критичных операций)
if [ "$EUID" -ne 0 ]; then 
    echo "⚠️  Этот скрипт требует sudo для настройки прав"
    echo "   Запусти: sudo ./setup-docker.sh"
    exit 1
fi

# Определяем текущего пользователя (если запущено с sudo)
if [ -n "$SUDO_USER" ]; then
    DOCKER_USER="$SUDO_USER"
else
    DOCKER_USER="$USER"
fi

echo "👤 Пользователь: $DOCKER_USER"
echo ""

# 1. Проверяем/создаем группу docker
if ! getent group docker > /dev/null 2>&1; then
    echo "📦 Создание группы docker..."
    groupadd docker
    echo "✅ Группа docker создана"
else
    echo "✅ Группа docker уже существует"
fi

# 2. Добавляем пользователя в группу docker
if id -nG "$DOCKER_USER" | grep -qw docker; then
    echo "✅ Пользователь $DOCKER_USER уже в группе docker"
else
    echo "➕ Добавление пользователя $DOCKER_USER в группу docker..."
    usermod -aG docker "$DOCKER_USER"
    echo "✅ Пользователь добавлен в группу docker"
fi

# 3. Настраиваем права на Docker socket (если существует)
if [ -e /var/run/docker.sock ]; then
    echo "🔐 Настройка прав на Docker socket..."
    chown root:docker /var/run/docker.sock
    chmod 660 /var/run/docker.sock
    echo "✅ Права на Docker socket настроены"
else
    echo "⚠️  Docker socket не найден (возможно, Docker не запущен)"
fi

# 4. Проверяем Docker Desktop (для WSL)
if [ -f /mnt/c/Program\ Files/Docker/Docker/Docker\ Desktop.exe ] || [ -f /mnt/c/Program\ Files\ \(x86\)/Docker/Docker/Docker\ Desktop.exe ]; then
    echo ""
    echo "🪟 Обнаружен Docker Desktop для Windows"
    echo "   Убедись, что Docker Desktop запущен в Windows"
    echo "   И что включена опция: Settings → General → Use the WSL 2 based engine"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Настройка завершена!"
echo ""
echo "📝 Следующие шаги:"
echo ""
echo "   1. Выйди из системы и зайди снова"
echo "      (или выполни: newgrp docker)"
echo ""
echo "   2. Проверь работу Docker:"
echo "      docker ps"
echo ""
echo "   3. Если не работает, перезапусти Docker:"
echo "      sudo service docker restart  # Linux"
echo "      # или перезапусти Docker Desktop в Windows (WSL)"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

```
  DATABASES = {
      'default': {
          'ENGINE': 'django.db.backends.sqlite3',
          'NAME': BASE_DIR / 'db.sqlite3',
      }
  }
```

## Project Structure

```
.
├── exam/              # Django project settings
│   ├── config.py      # Configuration module for environment variables
│   ├── settings.py    # Django settings
│   └── urls.py        # URL configuration
├── myapp/             # Main application
│   ├── models.py      # Student model and monitoring models
│   ├── views.py       # API views
│   ├── serializers.py # Data validation
│   ├── middleware/    # Custom middleware
│   │   ├── correlation_id.py
│   │   ├── request_counter.py
│   │   └── latency.py
│   └── tests.py      # Integration tests
├── nginx/             # Nginx configuration
├── Dockerfile         # Web container definition
├── docker-compose.yml # Docker Compose configuration
└── requirements.txt   # Python dependencies

```


