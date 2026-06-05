web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
worker: celery -A app.tasks.notification_tasks worker --loglevel=info --pool=solo
