-- ==========================================================================
-- Os dados da Liga Sudoers que voce vai contar: os pedidos de vendas.
-- Uma linha por pedido. Dos pedidos sai tudo o que os paineis mostram.
-- ==========================================================================
DROP VIEW IF EXISTS public.vendas_mensais;
DROP TABLE IF EXISTS public.pedidos;

CREATE TABLE public.pedidos (
    id_pedido  integer PRIMARY KEY,
    dt_pedido  date         NOT NULL,
    regiao     text         NOT NULL,
    canal      text         NOT NULL,
    categoria  text         NOT NULL,
    valor      numeric(12,2) NOT NULL
);
