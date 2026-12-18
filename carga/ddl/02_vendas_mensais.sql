-- ==========================================================================
-- Uma visao pronta, no grao mes x regiao x canal x categoria. E a mesma
-- fonte que os paineis (Metabase) usariam. Voce pode partir dela ou dos
-- pedidos crus, como preferir.
-- ==========================================================================
CREATE OR REPLACE VIEW public.vendas_mensais AS
SELECT date_trunc('month', dt_pedido)::date AS mes,
       regiao,
       canal,
       categoria,
       count(*)      AS pedidos,
       sum(valor)    AS receita
FROM public.pedidos
GROUP BY 1, 2, 3, 4;
