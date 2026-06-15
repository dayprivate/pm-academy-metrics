CREATE TABLE IF NOT EXISTS `project.dataset.students` (
  student_id STRING NOT NULL,
  student_email STRING NOT NULL,
  student_name STRING NOT NULL,
  area STRING NOT NULL,
  course_id STRING NOT NULL,
  enrollment_status STRING NOT NULL,
  created_at TIMESTAMP NOT NULL,
  updated_at TIMESTAMP NOT NULL
);

