.PHONY: sample pipeline views alerts export verify

sample:
	python scripts/generate_sample_data.py

pipeline:
	python scripts/run_pipeline.py --input data/sample --database artifacts/marketplace_mis.db

views:
	python scripts/run_sql_views.py --database artifacts/marketplace_mis.db

alerts:
	python scripts/run_anomaly_detection.py --database artifacts/marketplace_mis.db

export:
	python scripts/export_powerbi.py --database artifacts/marketplace_mis.db

verify: sample pipeline views alerts export
	python -m compileall -q src scripts
