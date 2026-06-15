CREATE TABLE IF NOT EXISTS `project.dataset.contents` (
  content_id STRING NOT NULL,
  module_id STRING NOT NULL,
  module_name STRING NOT NULL,
  content_name STRING NOT NULL,
  classroom_coursework_id STRING NOT NULL,
  form_id STRING NOT NULL,
  release_date TIMESTAMP,
  is_released BOOL NOT NULL
);

