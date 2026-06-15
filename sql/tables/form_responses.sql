CREATE TABLE IF NOT EXISTS `project.dataset.form_responses` (
  response_id STRING NOT NULL,
  form_id STRING NOT NULL,
  content_id STRING NOT NULL,
  student_email STRING NOT NULL,
  submitted_at TIMESTAMP NOT NULL,
  area STRING NOT NULL,
  score FLOAT64 NOT NULL,
  max_score FLOAT64 NOT NULL,
  normalized_score FLOAT64 NOT NULL,
  utility_rating INT64 NOT NULL,
  feedback_text STRING,
  created_at TIMESTAMP NOT NULL
);

