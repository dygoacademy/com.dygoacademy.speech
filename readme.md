# Start project

```bash
cd path/to/your/project
python3 -m venv whisper-env
source whisper-env/bin/activate

pip install mlx-whisper

uvicorn app.main:app --env-file .env --reload

```