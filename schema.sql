CREATE TABLE IF NOT EXISTS "mista" (
	"id" INTEGER NOT NULL,
	"nazev" TEXT NOT NULL,
	PRIMARY KEY("id")
) STRICT;
CREATE TABLE IF NOT EXISTS "nalezy" (
	"id" INTEGER NOT NULL,
	"nazev" TEXT NOT NULL,
	"id_mista" INTEGER NOT NULL,
	"datum" TEXT NOT NULL CHECK((datum GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' AND date(datum, '+0 days') = datum)),
	"poznamka" TEXT,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_mista") REFERENCES "mista"("id")
	ON UPDATE NO ACTION ON DELETE RESTRICT
) STRICT;