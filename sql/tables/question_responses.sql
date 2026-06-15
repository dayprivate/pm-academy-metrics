CREATE TABLE IF NOT EXISTS `project.dataset.question_responses` (
  response_id STRING NOT NULL,
  form_id STRING NOT NULL,
  question_id STRING NOT NULL,
  question_text STRING NOT NULL,
  answer_text STRING,
  points_earned FLOAT64,
  points_possible FLOAT64,
  is_correct BOOL
);

