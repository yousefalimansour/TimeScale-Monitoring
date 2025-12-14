CREATE EXTENSION IF NOT EXISTS timescaledb;
CREATE TABLE metrics (
    time TIMESTAMPTZ NOT NULL,
    device_id TEXT,
    metric_type TEXT,
    value DOUBLE PRECISION
);
SELECT create_hypertable('metrics', 'time');