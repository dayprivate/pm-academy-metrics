# Modelo de datos

## students

- `student_id`
- `student_email`
- `student_name`
- `area`
- `course_id`
- `enrollment_status`
- `created_at`
- `updated_at`

## contents

- `content_id`
- `module_id`
- `module_name`
- `content_name`
- `classroom_coursework_id`
- `form_id`
- `release_date`
- `is_released`

## form_responses

- `response_id`
- `form_id`
- `content_id`
- `student_email`
- `submitted_at`
- `area`
- `score`
- `max_score`
- `normalized_score`
- `utility_rating`
- `feedback_text`
- `created_at`

## question_responses

- `response_id`
- `form_id`
- `question_id`
- `question_text`
- `answer_text`
- `points_earned`
- `points_possible`
- `is_correct`

## completion_status

Vista calculada esperada:

- `student_email`
- `content_id`
- `module_id`
- `status`
- `submitted_at`
- `days_to_complete`

