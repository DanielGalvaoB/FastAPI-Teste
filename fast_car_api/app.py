from fastapi import FastAPI

from fast_car_api import routers

app = FastAPI(
    title='Fast Car API',
    description='API para gerenciamento de carros',
    version='0.1.0',
)


app.include_router(routers.router)


@app.get('/')
def read_root():
    return {'status': 'API is running'}
