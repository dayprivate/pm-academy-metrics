SELECT
  COUNT(DISTINCT student_email) AS total_students,
  COUNT(DISTINCT CASE WHEN is_released THEN module_id END) AS released_modules,
  COUNT(DISTINCT CASE WHEN is_released THEN content_id END) AS released_contents
FROM `project.dataset.students`
CROSS JOIN `project.dataset.contents`;

