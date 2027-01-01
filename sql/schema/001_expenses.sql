-- +goose Up
CREATE TABLE expenses(
    id BIGSERIAL PRIMARY KEY,
    category TEXT NOT NULL,
    amount FLOAT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- +goose Down
DROP TABLE expenses;