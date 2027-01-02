from celery import Celery

app = Celery("tasks", broker="pyamqp://guest:localhost//")

# broker rabbitmq - amqp://localhost
# broker redis -  redis://localhost


@app.task
def add(x,y):
    return x+y