CREATE OR REPLACE VIEW `project.dataset.completion_status` AS
SELECT
  s.student_email,
  c.content_id,
  c.module_id,
  CASE
    WHEN fr.response_id IS NULL THEN 'pending'
    ELSE 'completed'
  END AS status,
  fr.submitted_at,
  DATE_DIFF(DATE(fr.submitted_at), DATE(c.release_date), DAY) AS days_to_complete
FROM `project.dataset.students` s
CROSS JOIN `project.dataset.contents` c
LEFT JOIN `project.dataset.form_responses` fr
  ON s.student_email = fr.student_email
 AND c.content_id = fr.content_id
WHERE c.is_released = TRUE;

