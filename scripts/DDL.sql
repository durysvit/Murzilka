-- public.declarants

-- Drop table

-- DROP TABLE public.declarants;

CREATE TABLE public.declarants (
	id serial4 NOT NULL,
	external_id varchar(128) NULL,
	last_name varchar(128) NOT NULL,
	first_name varchar(128) NOT NULL,
	middle_name varchar(128) NULL,
	CONSTRAINT declarants_pkey PRIMARY KEY (id),
	CONSTRAINT uq_declarant_full_name UNIQUE (last_name, first_name, middle_name)
);
CREATE INDEX ix_declarants_external_id ON public.declarants USING btree (external_id);
CREATE INDEX ix_declarants_first_name ON public.declarants USING btree (first_name);
CREATE INDEX ix_declarants_last_name ON public.declarants USING btree (last_name);


-- public.declarations

-- Drop table

-- DROP TABLE public.declarations;

CREATE TABLE public.declarations (
	id serial4 NOT NULL,
	declarant_id int4 NOT NULL,
	external_id varchar(128) NULL,
	declaration_date varchar(64) NULL,
	work_place_name varchar(512) NULL,
	work_post varchar(512) NULL,
	raw_payload jsonb NULL,
	declaration_year int4 NULL,
	declaration_type varchar(128) NULL,
	organization_code varchar(64) NULL,
	CONSTRAINT declarations_pkey PRIMARY KEY (id),
	CONSTRAINT uq_declaration_external_id UNIQUE (external_id),
	CONSTRAINT declarations_declarant_id_fkey FOREIGN KEY (declarant_id) REFERENCES public.declarants(id) ON DELETE CASCADE
);
CREATE INDEX ix_declarations_declarant_id ON public.declarations USING btree (declarant_id);
CREATE INDEX ix_declarations_declaration_year ON public.declarations USING btree (declaration_year);