- No primary key, and ingredients pointed at a recipe by free text. Add `id` and a
  `recipe_id` foreign key (SQLite enforces it only with foreign keys turned on).
- Nothing was required. Add `NOT NULL`, and a default of 4 for `serves`.
- Nothing was range checked, and `minutes` was TEXT. Use INTEGER with `CHECK`.
