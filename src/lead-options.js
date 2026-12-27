// Answers offered in the enquiry steps, with the points each one adds to a lead's score.
// The form, the Worker and the chatbot tools all read this list.
export const timelines = { 'As soon as possible': 3, 'In 1 to 3 months': 2, 'Later': 1, 'Just looking': 0 };

export const budgets = {
  'Under KES 50,000': 0,
  'KES 50,000 to 150,000': 1,
  'KES 150,000 to 500,000': 2,
  'KES 500,000 to 1,000,000': 3,
  'Over KES 1,000,000': 3,
  'Not decided yet': 1,
};

// Points needed for each grade. Anything lower is cold.
export const HOT = 5;
export const WARM = 3;

// Messages that match are kept but graded as spam.
export const spamWords = /\b(backlinks?|guest post|domain authority|rank #?1|crypto|casino|web design proposal)\b/i;
