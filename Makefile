install:
		pip install --upgrade pip &&\
			pip install -r requirements.txt
		pip install --upgrade --no-deps --force-reinstall git+https://github.com/openai/whisper.git

test:
	python -m pytest -vv --cov=main --cov=calCLI --cov=mylib test_*.py

format:
	black *.py mylib/*.py

lint:
	pylint --disable=R,C --ignore-patterns=test_.*?py *.py mylib/*.py\
		 hugging-face/zero_shot_classification.py hugging-face/hf_whisper.py

container-lint:
	docker run --rm -i hadolint/hadolint < Dockerfile

refactor: format lint

checkgpu:
	echo "Checking GPU for PyTorch"
	python utils/verify_pytorch.py
	echo "Checking GPU for Tensorflow"
	python utils/verify_tf.py

deploy:
	#deploy goes here
	#aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 561744971673.dkr.ecr.us-east-1.amazonaws.com &&\
	#docker build -t logistics . &&\
	#docker tag logistics:latest 561744971673.dkr.ecr.us-east-1.amazonaws.com/logistics:latest &&\
	#docker push 561744971673.dkr.ecr.us-east-1.amazonaws.com/logistics:latest

all: install lint test format deploy