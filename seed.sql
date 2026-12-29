INSERT INTO categories (name, slug) VALUES
('Technical', 'technical'),
('Management', 'management'),
('Cultural', 'cultural'),
('Creative', 'creative'),
('Science & Knowledge', 'science-knowledge'),
('Gaming', 'gaming')
ON CONFLICT DO NOTHING;


-- Insert festival events

INSERT INTO events (
    category_id,
    name,
    slug,
    description
)
VALUES
(
    (SELECT id FROM categories WHERE slug = 'technical'),
    'ROBO RUSH',
    'robo-rush',
    'A robotics challenge focused on engineering, creativity and problem-solving.'
),
(
    (SELECT id FROM categories WHERE slug = 'technical'),
    'CODESTORM',
    'codestorm',
    'A programming challenge testing logical thinking and coding skills.'
),
(
    (SELECT id FROM categories WHERE slug = 'technical'),
    'CIRCUIT BREAKER',
    'circuit-breaker',
    'An electronics challenge involving circuits and technical problem-solving.'
),
(
    (SELECT id FROM categories WHERE slug = 'technical'),
    'INNOVATE X',
    'innovate-x',
    'A platform for presenting innovative ideas and engineering solutions.'
),
(
    (SELECT id FROM categories WHERE slug = 'management'),
    'BIZWARS',
    'bizwars',
    'A business strategy competition involving analytical decision-making.'
),
(
    (SELECT id FROM categories WHERE slug = 'management'),
    'STARTUP SPRINT',
    'startup-sprint',
    'A startup challenge focused on entrepreneurship and business ideas.'
),
(
    (SELECT id FROM categories WHERE slug = 'cultural'),
    'DANCEVERSE',
    'danceverse',
    'A celebration of dance, choreography and artistic expression.'
),
(
    (SELECT id FROM categories WHERE slug = 'cultural'),
    'SOUNDWAVE',
    'soundwave',
    'A musical platform celebrating talent and creativity.'
),
(
    (SELECT id FROM categories WHERE slug = 'creative'),
    'FRAME IT',
    'frame-it',
    'A creative visual storytelling and photography challenge.'
),
(
    (SELECT id FROM categories WHERE slug = 'creative'),
    'PIXEL PERFECT',
    'pixel-perfect',
    'A digital creativity challenge involving visual design.'
),
(
    (SELECT id FROM categories WHERE slug = 'science-knowledge'),
    'COSMIC QUEST',
    'cosmic-quest',
    'A science and astronomy challenge exploring the universe.'
),
(
    (SELECT id FROM categories WHERE slug = 'gaming'),
    'GAME ON',
    'game-on',
    'A competitive gaming event testing strategy and coordination.'
)
ON CONFLICT (slug) DO NOTHING;
