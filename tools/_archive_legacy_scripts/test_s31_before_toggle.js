
  // ============================================================================
  // BANCO DE DADOS OFICIAL DE CICLOS E LANÇAMENTOS REAIS (JUNHO A OUTUBRO 2026)
  // ============================================================================
  window.appCyclesData = {
    "out_2026": {
      "key": "out_2026",
      "name": "Outubro 2026",
      "tag": "05/Out a 04/Nov - 2026",
      "salario": 5691.00,
      "extras": 200.00, // Juros terreno
      "totalReceitas": 5891.00,
      "totalDespesas": 6088.83,
      "transactions": [
        // Fixas e Parceladas
        { id: 101, data: "2026-10-05", descricao: "Condomínio + Água + Gás", categoria: "Moradia", valor: 575.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 102, data: "2026-10-05", descricao: "Aluguel", categoria: "Moradia", valor: 1500.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 103, data: "2026-10-10", descricao: "Luz", categoria: "Moradia", valor: 110.47, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Rodrigo" },
        { id: 104, data: "2026-10-15", descricao: "Claro Internet (Débito Automático)", categoria: "Serviços", valor: 74.90, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Rodrigo" },
        { id: 105, data: "2026-10-15", descricao: "Vivo Marcia", categoria: "Serviços", valor: 51.00, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Marcia" },
        { id: 106, data: "2026-10-15", descricao: "Vivo Rodrigo", categoria: "Serviços", valor: 108.42, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Rodrigo" },
        { id: 107, data: "2026-10-15", descricao: "Tim Fixo", categoria: "Serviços", valor: 15.90, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Rodrigo" },
        { id: 108, data: "2026-10-10", descricao: "Riachuelo (1/3)", categoria: "Vestuário", valor: 44.72, tipo: "Despesa Parcelada", parcelaAtual: 1, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 109, data: "2026-10-10", descricao: "Riachuelo (1/3)", categoria: "Vestuário", valor: 35.87, tipo: "Despesa Parcelada", parcelaAtual: 1, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 110, data: "2026-10-10", descricao: "Riachuelo (3/3)", categoria: "Vestuário", valor: 63.31, tipo: "Despesa Parcelada", parcelaAtual: 3, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 111, data: "2026-10-10", descricao: "Riachuelo (3/3)", categoria: "Vestuário", valor: 79.99, tipo: "Despesa Parcelada", parcelaAtual: 3, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 112, data: "2026-10-10", descricao: "Riachuelo (3/3)", categoria: "Vestuário", valor: 83.33, tipo: "Despesa Parcelada", parcelaAtual: 3, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 113, data: "2026-10-10", descricao: "Renner (3/3)", categoria: "Vestuário", valor: 81.83, tipo: "Despesa Parcelada", parcelaAtual: 3, totalParcelas: 3, status: "Pendente", responsavel: "Marcia" },
        { id: 114, data: "2026-10-10", descricao: "Renner (2/7)", categoria: "Vestuário", valor: 39.50, tipo: "Despesa Parcelada", parcelaAtual: 2, totalParcelas: 7, status: "Pendente", responsavel: "Marcia" },
        { id: 115, data: "2026-10-10", descricao: "Cenja", categoria: "Serviços", valor: 70.00, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Rodrigo" },
        { id: 116, data: "2026-10-12", descricao: "Remédio Marcia", categoria: "Saúde", valor: 40.00, tipo: "Despesa", status: "Pendente", responsavel: "Marcia" },
        { id: 117, data: "2026-10-13", descricao: "Absorventes", categoria: "Saúde", valor: 30.00, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 118, data: "2026-10-06", descricao: "Passagem Rodrigo (Transporte)", categoria: "Transporte", valor: 205.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 119, data: "2026-10-06", descricao: "Passagem Marcia (5 dias)", categoria: "Transporte", valor: 54.00, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 120, data: "2026-10-08", descricao: "Plano Pantone", categoria: "Assinaturas", valor: 109.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 121, data: "2026-10-10", descricao: "Ração Thor (Pet)", categoria: "Pets", valor: 55.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 122, data: "2026-10-11", descricao: "Dentinho Pet (Breeds 2 pcts)", categoria: "Pets", valor: 60.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 123, data: "2026-10-12", descricao: "Fralda", categoria: "Saúde", valor: 30.00, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 124, data: "2026-10-15", descricao: "IPTU (9/10)", categoria: "Impostos", valor: 100.22, tipo: "Despesa Parcelada", parcelaAtual: 9, totalParcelas: 10, status: "Pendente", responsavel: "Rodrigo" },
        { id: 125, data: "2026-10-07", descricao: "Plano de Saúde Amil (Rodrigo 611,39 / Marcia 536,31)", categoria: "Saúde", valor: 1147.70, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },

        // Supermercado Detalhado (R$ 813,44)
        { id: 130, data: "2026-10-07", descricao: "Supermercado Extra", categoria: "Alimentação", valor: 13.30, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 131, data: "2026-10-08", descricao: "Supermercado Dia", categoria: "Alimentação", valor: 45.09, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 132, data: "2026-10-09", descricao: "Supermercado Dia", categoria: "Alimentação", valor: 38.85, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 133, data: "2026-10-11", descricao: "Supermercado Dia", categoria: "Alimentação", valor: 33.14, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 134, data: "2026-10-12", descricao: "Carnes Nobreza (Açougue)", categoria: "Alimentação", valor: 63.02, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 135, data: "2026-10-13", descricao: "Rede Plus Supermercados", categoria: "Alimentação", valor: 22.52, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 136, data: "2026-10-14", descricao: "Roldão Atacadista (Compra Mensal)", categoria: "Alimentação", valor: 499.38, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 137, data: "2026-10-16", descricao: "Mercadinho de Bairro", categoria: "Alimentação", valor: 5.30, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 138, data: "2026-10-17", descricao: "Mercadinho de Bairro", categoria: "Alimentação", valor: 21.70, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 139, data: "2026-10-18", descricao: "Mercadinho de Bairro", categoria: "Alimentação", valor: 14.90, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 140, data: "2026-10-19", descricao: "Mercadinho de Bairro", categoria: "Alimentação", valor: 10.90, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 141, data: "2026-10-20", descricao: "Mercadinho de Bairro", categoria: "Alimentação", valor: 14.45, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 142, data: "2026-10-21", descricao: "Mercadinho de Bairro", categoria: "Alimentação", valor: 10.80, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 143, data: "2026-10-15", descricao: "Supermercado Dia (NFC-e Limão/Mexerica)", categoria: "Alimentação", valor: 20.09, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },

        // Despesas Variáveis (R$ 492,89)
        { id: 150, data: "2026-10-06", descricao: "Maree", categoria: "Lazer", valor: 50.95, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 151, data: "2026-10-07", descricao: "Habib's", categoria: "Alimentação", valor: 6.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 152, data: "2026-10-07", descricao: "Habib's", categoria: "Alimentação", valor: 13.96, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 153, data: "2026-10-08", descricao: "Habib's", categoria: "Alimentação", valor: 24.95, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 154, data: "2026-10-09", descricao: "Loja de Biscoitos", categoria: "Alimentação", valor: 8.50, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 155, data: "2026-10-10", descricao: "Droga Leste Farmácia", categoria: "Saúde", valor: 18.99, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 156, data: "2026-10-10", descricao: "BMP", categoria: "Outros", valor: 5.99, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 157, data: "2026-10-11", descricao: "Padaria Bela Paulista", categoria: "Alimentação", valor: 2.51, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 158, data: "2026-10-11", descricao: "Padaria Bela Paulista", categoria: "Alimentação", valor: 2.51, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 159, data: "2026-10-12", descricao: "Padaria Bela Paulista", categoria: "Alimentação", valor: 4.63, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 160, data: "2026-10-12", descricao: "Padaria Bela Paulista", categoria: "Alimentação", valor: 2.73, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 161, data: "2026-10-13", descricao: "Restaurante Vila Palazzo", categoria: "Alimentação", valor: 40.99, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 162, data: "2026-10-13", descricao: "Padaria Bela Paulista", categoria: "Alimentação", valor: 3.63, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 163, data: "2026-10-14", descricao: "Vale Saúde Vivo", categoria: "Saúde", valor: 21.63, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 164, data: "2026-10-14", descricao: "Glifage Farmácia", categoria: "Saúde", valor: 8.99, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 165, data: "2026-10-15", descricao: "Komos", categoria: "Outros", valor: 35.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 166, data: "2026-10-16", descricao: "iFood Lanche", categoria: "Alimentação", valor: 10.90, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 167, data: "2026-10-16", descricao: "iFood Refeição", categoria: "Alimentação", valor: 18.89, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 168, data: "2026-10-17", descricao: "Galego do Milho", categoria: "Alimentação", valor: 12.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 169, data: "2026-10-17", descricao: "Lojas Mel Utilidades", categoria: "Moradia", valor: 5.99, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 170, data: "2026-10-18", descricao: "Feira Pastel", categoria: "Alimentação", valor: 28.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 171, data: "2026-10-18", descricao: "Feira Frutas e Legumes", categoria: "Alimentação", valor: 15.00, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 172, data: "2026-10-18", descricao: "Feira Livre", categoria: "Alimentação", valor: 10.00, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 173, data: "2026-10-18", descricao: "Feira Livre", categoria: "Alimentação", valor: 11.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 174, data: "2026-10-18", descricao: "Feira Livre", categoria: "Alimentação", valor: 4.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 175, data: "2026-10-19", descricao: "Uber Viagem", categoria: "Transporte", valor: 18.39, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 176, data: "2026-10-19", descricao: "Uber Viagem", categoria: "Transporte", valor: 15.39, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 177, data: "2026-10-20", descricao: "Uber Viagem", categoria: "Transporte", valor: 20.43, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 178, data: "2026-10-20", descricao: "Lanchonete CN", categoria: "Alimentação", valor: 11.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 179, data: "2026-10-21", descricao: "Farmácia Pague Menos", categoria: "Saúde", valor: 9.69, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 180, data: "2026-10-21", descricao: "Droga Leste Farmácia", categoria: "Saúde", valor: 32.86, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 181, data: "2026-10-22", descricao: "Farmácia Pague Menos", categoria: "Saúde", valor: 9.69, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 182, data: "2026-10-22", descricao: "Saco de Lixo e Fita Crepe", categoria: "Moradia", valor: 19.90, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },

        // Receitas do Ciclo Outubro
        { id: 190, data: "2026-10-05", descricao: "Salário Rodrigo", categoria: "Salário", valor: 5691.00, tipo: "Receita", status: "Recebido", responsavel: "Rodrigo" },
        { id: 191, data: "2026-10-05", descricao: "Rendimento / Juros Terreno", categoria: "Investimentos", valor: 200.00, tipo: "Receita", status: "Recebido", responsavel: "Rodrigo" }
      ]
    },

    "set_2026": {
      "key": "set_2026",
      "name": "Setembro 2026",
      "tag": "05/Set a 04/Out - 2026",
      "salario": 4678.00,
      "extras": 200.00,
      "totalReceitas": 4878.00,
      "totalDespesas": 3468.20,
      "transactions": [
        { id: 201, data: "2026-09-05", descricao: "Condomínio + Água + Gás", categoria: "Moradia", valor: 575.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 202, data: "2026-09-05", descricao: "Aluguel", categoria: "Moradia", valor: 1700.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 203, data: "2026-09-10", descricao: "Luz", categoria: "Moradia", valor: 110.47, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 204, data: "2026-09-15", descricao: "Claro Internet (Débito Automático)", categoria: "Serviços", valor: 74.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 205, data: "2026-09-15", descricao: "Vivo Marcia", categoria: "Serviços", valor: 51.00, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Marcia" },
        { id: 206, data: "2026-09-15", descricao: "Vivo Rodrigo", categoria: "Serviços", valor: 108.42, tipo: "Despesa Fixa", status: "Pendente", responsavel: "Rodrigo" },
        { id: 207, data: "2026-09-15", descricao: "Tim Fixo", categoria: "Serviços", valor: 15.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 208, data: "2026-09-12", descricao: "Remédio Marcia", categoria: "Saúde", valor: 40.00, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 209, data: "2026-09-10", descricao: "Riachuelo (2/3)", categoria: "Vestuário", valor: 63.31, tipo: "Despesa Parcelada", parcelaAtual: 2, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 210, data: "2026-09-10", descricao: "Riachuelo (2/3)", categoria: "Vestuário", valor: 79.99, tipo: "Despesa Parcelada", parcelaAtual: 2, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 211, data: "2026-09-10", descricao: "Riachuelo (2/3)", categoria: "Vestuário", valor: 83.33, tipo: "Despesa Parcelada", parcelaAtual: 2, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 212, data: "2026-09-10", descricao: "Renner (2/3)", categoria: "Vestuário", valor: 81.83, tipo: "Despesa Parcelada", parcelaAtual: 2, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 213, data: "2026-09-10", descricao: "Renner (1/7)", categoria: "Vestuário", valor: 39.50, tipo: "Despesa Parcelada", parcelaAtual: 1, totalParcelas: 7, status: "Pago", responsavel: "Marcia" },
        { id: 214, data: "2026-09-10", descricao: "Cenja", categoria: "Serviços", valor: 70.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 215, data: "2026-09-06", descricao: "Passagem Rodrigo (19 dias)", categoria: "Transporte", valor: 206.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 216, data: "2026-09-06", descricao: "Passagem Marcia", categoria: "Transporte", valor: 54.00, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 217, data: "2026-09-08", descricao: "Plano Pantone", categoria: "Assinaturas", valor: 104.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 218, data: "2026-09-07", descricao: "Plano Marcia Amil", categoria: "Saúde", valor: 500.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Marcia" },
        { id: 219, data: "2026-09-15", descricao: "IPTU (8/10)", categoria: "Impostos", valor: 100.22, tipo: "Despesa Parcelada", parcelaAtual: 8, totalParcelas: 10, status: "Pendente", responsavel: "Rodrigo" },
        { id: 220, data: "2026-09-14", descricao: "Supermercado Mensal", categoria: "Alimentação", valor: 900.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 221, data: "2026-09-15", descricao: "Cetelem Acordo", categoria: "Dívidas", valor: 1503.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 230, data: "2026-09-05", descricao: "Salário Rodrigo", categoria: "Salário", valor: 4678.00, tipo: "Receita", status: "Recebido", responsavel: "Rodrigo" },
        { id: 231, data: "2026-09-05", descricao: "Juros Terreno", categoria: "Investimentos", valor: 200.00, tipo: "Receita", status: "Recebido", responsavel: "Rodrigo" }
      ]
    },

    "ago_2026": {
      "key": "ago_2026",
      "name": "Agosto 2026",
      "tag": "05/Ago a 04/Set - 2026",
      "salario": 4678.00,
      "extras": 200.00,
      "totalReceitas": 4878.00,
      "totalDespesas": 2107.41,
      "transactions": [
        { id: 301, data: "2026-08-05", descricao: "Condomínio + Água + Gás", categoria: "Moradia", valor: 631.89, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 302, data: "2026-08-10", descricao: "Luz", categoria: "Moradia", valor: 160.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 303, data: "2026-08-15", descricao: "Claro Internet (Débito Automático)", categoria: "Serviços", valor: 74.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 304, data: "2026-08-15", descricao: "Vivo Marcia", categoria: "Serviços", valor: 49.72, tipo: "Despesa Fixa", status: "Pago", responsavel: "Marcia" },
        { id: 305, data: "2026-08-15", descricao: "Vivo Rodrigo", categoria: "Serviços", valor: 105.70, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 306, data: "2026-08-15", descricao: "Tim Fixo", categoria: "Serviços", valor: 15.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 307, data: "2026-08-10", descricao: "Riachuelo (3/3)", categoria: "Vestuário", valor: 100.00, tipo: "Despesa Parcelada", parcelaAtual: 3, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 308, data: "2026-08-10", descricao: "Cenja", categoria: "Serviços", valor: 50.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 309, data: "2026-08-06", descricao: "Passagem Rodrigo (19 dias)", categoria: "Transporte", valor: 206.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 310, data: "2026-08-08", descricao: "Plano Pantone", categoria: "Assinaturas", valor: 104.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 311, data: "2026-08-07", descricao: "Plano Marcia Amil", categoria: "Saúde", valor: 500.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Marcia" },
        { id: 312, data: "2026-08-15", descricao: "IPTU (7/10)", categoria: "Impostos", valor: 100.22, tipo: "Despesa Parcelada", parcelaAtual: 7, totalParcelas: 10, status: "Pendente", responsavel: "Rodrigo" },
        { id: 320, data: "2026-08-05", descricao: "Salário Rodrigo", categoria: "Salário", valor: 4678.00, tipo: "Receita", status: "Recebido", responsavel: "Rodrigo" }
      ]
    },

    "jul_2026": {
      "key": "jul_2026",
      "name": "Julho 2026",
      "tag": "05/Jul a 04/Ago - 2026",
      "salario": 4678.00,
      "extras": 200.00,
      "totalReceitas": 4878.00,
      "totalDespesas": 5413.43,
      "transactions": [
        { id: 401, data: "2026-07-05", descricao: "Condomínio + Água + Gás", categoria: "Moradia", valor: 631.89, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 402, data: "2026-07-10", descricao: "Luz", categoria: "Moradia", valor: 151.69, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 403, data: "2026-07-15", descricao: "Claro Internet (Débito Automático)", categoria: "Serviços", valor: 74.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 404, data: "2026-07-15", descricao: "Vivo Marcia", categoria: "Serviços", valor: 49.72, tipo: "Despesa Fixa", status: "Pago", responsavel: "Marcia" },
        { id: 405, data: "2026-07-15", descricao: "Vivo Rodrigo", categoria: "Serviços", valor: 105.70, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 406, data: "2026-07-07", descricao: "Microondas (07/07 - Final)", categoria: "Eletro", valor: 60.97, tipo: "Despesa Parcelada", parcelaAtual: 7, totalParcelas: 7, status: "Pago", responsavel: "Rodrigo" },
        { id: 407, data: "2026-07-15", descricao: "Tim Fixo", categoria: "Serviços", valor: 15.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 408, data: "2026-07-10", descricao: "Riachuelo (2/3)", categoria: "Vestuário", valor: 100.00, tipo: "Despesa Parcelada", parcelaAtual: 2, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 409, data: "2026-07-10", descricao: "Renner (3/3 - Final)", categoria: "Vestuário", valor: 49.93, tipo: "Despesa Parcelada", parcelaAtual: 3, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 410, data: "2026-07-10", descricao: "Renner Virtual Sapato (5/7)", categoria: "Vestuário", valor: 35.78, tipo: "Despesa Parcelada", parcelaAtual: 5, totalParcelas: 7, status: "Pago", responsavel: "Marcia" },
        { id: 411, data: "2026-07-10", descricao: "Renner Virtual Pantalona (5/5 - Final)", categoria: "Vestuário", valor: 30.78, tipo: "Despesa Parcelada", parcelaAtual: 5, totalParcelas: 5, status: "Pago", responsavel: "Marcia" },
        { id: 412, data: "2026-07-10", descricao: "Cenja", categoria: "Serviços", valor: 70.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 413, data: "2026-07-06", descricao: "Passagem Rodrigo (19 dias)", categoria: "Transporte", valor: 206.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 414, data: "2026-07-08", descricao: "Plano Pantone", categoria: "Assinaturas", valor: 104.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 415, data: "2026-07-07", descricao: "Plano Marcia (Amil)", categoria: "Saúde", valor: 500.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Marcia" },
        { id: 416, data: "2026-07-10", descricao: "Mônica Empréstimo", categoria: "Dívidas", valor: 400.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 417, data: "2026-07-10", descricao: "Rodrigo Nubank (Negociação)", categoria: "Dívidas", valor: 890.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 418, data: "2026-07-10", descricao: "Nubank Marcia", categoria: "Dívidas", valor: 1185.63, tipo: "Despesa", status: "Pago", responsavel: "Marcia" },
        { id: 419, data: "2026-07-07", descricao: "Plano de Saúde Lever", categoria: "Saúde", valor: 465.10, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 420, data: "2026-07-15", descricao: "IPTU (Fev a Jul Quitado)", categoria: "Impostos", valor: 100.22, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 430, data: "2026-07-05", descricao: "Salário Rodrigo", categoria: "Salário", valor: 4678.00, tipo: "Receita", status: "Recebido", responsavel: "Rodrigo" }
      ]
    },

    "jun_2026": {
      "key": "jun_2026",
      "name": "Junho 2026",
      "tag": "05/Jun a 04/Jul - 2026",
      "salario": 4678.00,
      "extras": 0.00,
      "totalReceitas": 4678.00,
      "totalDespesas": 1643.79,
      "transactions": [
        { id: 501, data: "2026-06-05", descricao: "Condomínio + Água + Gás", categoria: "Moradia", valor: 645.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 502, data: "2026-06-10", descricao: "Luz", categoria: "Moradia", valor: 160.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 503, data: "2026-06-15", descricao: "Claro Internet (Débito Automático)", categoria: "Serviços", valor: 54.90, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 504, data: "2026-06-15", descricao: "Vivo Marcia", categoria: "Serviços", valor: 44.74, tipo: "Despesa Fixa", status: "Pago", responsavel: "Marcia" },
        { id: 505, data: "2026-06-15", descricao: "Vivo Rodrigo", categoria: "Serviços", valor: 35.85, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 506, data: "2026-06-07", descricao: "Microondas (06/07)", categoria: "Eletro", valor: 60.97, tipo: "Despesa Parcelada", parcelaAtual: 6, totalParcelas: 7, status: "Pago", responsavel: "Rodrigo" },
        { id: 507, data: "2026-06-10", descricao: "Renner (5/5 - Final)", categoria: "Vestuário", valor: 59.94, tipo: "Despesa Parcelada", parcelaAtual: 5, totalParcelas: 5, status: "Pago", responsavel: "Marcia" },
        { id: 508, data: "2026-06-10", descricao: "Renner (2/3)", categoria: "Vestuário", valor: 49.93, tipo: "Despesa Parcelada", parcelaAtual: 2, totalParcelas: 3, status: "Pago", responsavel: "Marcia" },
        { id: 509, data: "2026-06-10", descricao: "Renner Virtual Sapato (4/7)", categoria: "Vestuário", valor: 35.78, tipo: "Despesa Parcelada", parcelaAtual: 4, totalParcelas: 7, status: "Pago", responsavel: "Marcia" },
        { id: 510, data: "2026-06-10", descricao: "Renner Virtual Pantalona (4/5)", categoria: "Vestuário", valor: 30.78, tipo: "Despesa Parcelada", parcelaAtual: 4, totalParcelas: 5, status: "Pago", responsavel: "Marcia" },
        { id: 511, data: "2026-06-06", descricao: "Passagem Rodrigo (20 dias)", categoria: "Transporte", valor: 216.00, tipo: "Despesa", status: "Pago", responsavel: "Rodrigo" },
        { id: 512, data: "2026-06-08", descricao: "Plano Pantone", categoria: "Assinaturas", valor: 104.00, tipo: "Despesa Fixa", status: "Pago", responsavel: "Rodrigo" },
        { id: 520, data: "2026-06-05", descricao: "Salário Rodrigo", categoria: "Salário", valor: 4678.00, tipo: "Receita", status: "Recebido", responsavel: "Rodrigo" }
      ]
    }
  };

  // Ciclo Ativo Atual
  window.currentActiveCycleKey = localStorage.getItem('ctrlpig_active_cycle') || 'out_2026';

  const MONTHS_FULL_PT = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Mai', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro'];
  MONTHS_FULL_PT[4] = 'Maio';
  const MONTHS_SHORT_PT = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'];

  window.formatCycleShortSubtitle = function(tagStr) {
    if (!tagStr) return '05/Out a 04/Nov';
    return String(tagStr).replace(/\s*-\s*\d{4}$/, '').replace(/\s+\d{4}$/, '').trim();
  };

  window.computeStandardCycleFromDates = function(startIso, endIso) {
    const parseIso = (iso, fallback) => {
      const parts = String(iso || fallback).split('-');
      if (parts.length !== 3) return { y: 2026, m: 10, d: 5 };
      return {
        y: parseInt(parts[0], 10) || 2026,
        m: Math.max(0, Math.min(11, (parseInt(parts[1], 10) || 11) - 1)),
        d: Math.max(1, Math.min(31, parseInt(parts[2], 10) || 5))
      };
    };
    const s = parseIso(startIso, '2026-11-05');
    const e = parseIso(endIso, '2026-12-04');

    const monthName = MONTHS_FULL_PT[s.m];
    const sShort = MONTHS_SHORT_PT[s.m];
    const eShort = MONTHS_SHORT_PT[e.m];
    const ddStart = String(s.d).padStart(2, '0');
    const ddEnd = String(e.d).padStart(2, '0');

    const name = `${monthName} ${s.y}`;
    const subtitle = `${ddStart}/${sShort} a ${ddEnd}/${eShort}`;
    const fullTag = `${subtitle} - ${e.y}`;
    const key = `${sShort.toLowerCase()}_${s.y}_${ddStart}_${ddEnd}${eShort.toLowerCase()}`;
    return {
      key,
      name,
      subtitle,
      tag: fullTag,
      startIso: `${s.y}-${String(s.m + 1).padStart(2, '0')}-${ddStart}`,
      endIso: `${e.y}-${String(e.m + 1).padStart(2, '0')}-${ddEnd}`,
      yearNum: s.y,
      monthNum: s.m + 1
    };
  };

  window.onStandardCycleStartChanged = function() {
    const startEl = document.getElementById('inputStandardCycleStartDate');
    const endEl = document.getElementById('inputStandardCycleEndDate');
    if (startEl && endEl && startEl.value) {
      const parts = startEl.value.split('-');
      if (parts.length === 3) {
        const y = parseInt(parts[0], 10);
        const m = parseInt(parts[1], 10) - 1;
        const d = parseInt(parts[2], 10);
        let targetDate;
        if (d === 1) {
          targetDate = new Date(y, m + 1, 0);
        } else {
          targetDate = new Date(y, m + 1, d - 1);
        }
        const ey = targetDate.getFullYear();
        const em = String(targetDate.getMonth() + 1).padStart(2, '0');
        const ed = String(targetDate.getDate()).padStart(2, '0');
        endEl.value = `${ey}-${em}-${ed}`;
      }
    }
    window.updateStandardCyclePreview();
  };

  window.updateStandardCyclePreview = function() {
    const startEl = document.getElementById('inputStandardCycleStartDate');
    const endEl = document.getElementById('inputStandardCycleEndDate');
    if (!startEl || !endEl) return;
    const info = window.computeStandardCycleFromDates(startEl.value, endEl.value);
    const titlePrev = document.getElementById('previewStandardCycleTitle');
    const subPrev = document.getElementById('previewStandardCycleSub');
    const nameInp = document.getElementById('inputNewCycleName');
    const startInp = document.getElementById('inputNewCycleStart');
    const endInp = document.getElementById('inputNewCycleEnd');
    if (titlePrev) titlePrev.textContent = info.name;
    if (subPrev) subPrev.textContent = info.subtitle;
    if (nameInp) nameInp.value = info.name;
    if (startInp) startInp.value = info.subtitle.split(' a ')[0] || '';
    if (endInp) endInp.value = info.subtitle.split(' a ')[1] || '';
  };

  window.getTrashedCyclesMap = function() {
    try {
      const raw = localStorage.getItem('ctrlpig_trashed_cycles_v1');
      if (raw) {
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed === 'object') return parsed;
      }
    } catch (e) {}
    return {};
  };

  window.saveTrashedCyclesMap = function(mapObj) {
    try {
      localStorage.setItem('ctrlpig_trashed_cycles_v1', JSON.stringify(mapObj || {}));
    } catch (e) {}
  };

  // Função auxiliar para extrair receitas fixas (Salário/Rendimento), despesas fixas e parcelas ativas do ciclo base
  window.buildRecurringTransactionsForCycle = function(sourceTxs, sourceCycleObj, info) {
    const list = Array.isArray(sourceTxs) ? sourceTxs : [];
    const mNum = String(info.monthNum || 11).padStart(2, '0');
    const yNum = String(info.yearNum || 2026);
    const result = [];
    let idOffset = 1;

    // 1. RECEITAS FIXAS DO MÊS ANTERIOR (Salário, Rendimento fixo, Pró-labore, Aposentadoria)
    const fixedIncomes = list.filter(t => {
      if (!t || t.tipo !== 'Receita') return false;
      const cat = String(t.categoria || '').toLowerCase();
      const desc = String(t.descricao || '').toLowerCase();
      return cat === 'salário' || cat === 'salario' || cat === 'investimentos' || t.fixa === true ||
             /sal[áa]rio|remunera[çc][ãa]o|pro-labore|aposentadoria|pens[ãa]o|rendimento|juros\s+terreno|aluguel|fixa|mensal/i.test(desc + ' ' + cat);
    });

    if (fixedIncomes.length > 0) {
      fixedIncomes.forEach(inc => {
        const origDay = (inc.data && inc.data.split('-')[2]) ? inc.data.split('-')[2] : '05';
        result.push({
          ...inc,
          id: Date.now() + (idOffset++),
          data: `${yNum}-${mNum}-${origDay}`,
          ciclo: info.tag,
          status: 'Recebido'
        });
      });
    } else if (sourceCycleObj && Number(sourceCycleObj.salario) > 0) {
      const activeUser = (window.currentUserSession && window.currentUserSession.nome) ? String(window.currentUserSession.nome).split(' ')[0] : 'Rodrigo';
      result.push({
        id: Date.now() + (idOffset++),
        data: `${yNum}-${mNum}-05`,
        descricao: `Salário ${activeUser}`,
        categoria: 'Salário',
        valor: Number(sourceCycleObj.salario),
        tipo: 'Receita',
        status: 'Recebido',
        responsavel: activeUser,
        ciclo: info.tag
      });
    }

    // 2. DESPESAS FIXAS DO MÊS ANTERIOR
    list.filter(t => {
      if (!t || t.tipo === 'Receita') return false;
      return t.tipo === 'Despesa Fixa' || t.categoria === 'Fixa' ||
             (t.categoria === 'Moradia' && !/utilidades|saco de lixo|fita crepe/i.test(t.descricao || ''));
    }).forEach(f => {
      const origDay = (f.data && f.data.split('-')[2]) ? f.data.split('-')[2] : '05';
      result.push({
        ...f,
        id: Date.now() + (idOffset++),
        data: `${yNum}-${mNum}-${origDay}`,
        ciclo: info.tag,
        status: 'Pendente'
      });
    });

    // 3. PARCELAS ATIVAS DO MÊS ANTERIOR (Avança ex: 1/3 -> 2/3; ignora 3/3 finalizadas)
    list.forEach(p => {
      if (!p || p.tipo === 'Receita') return;
      let atual = Number(p.parcelaAtual || p.parcela_atual || 0);
      let total = Number(p.totalParcelas || p.total_parcelas || 0);
      const match = String(p.descricao || '').match(/\((\d+)\/(\d+)/);
      if (match) {
        atual = parseInt(match[1], 10);
        total = parseInt(match[2], 10);
      }
      if (total > 1 && atual > 0 && atual < total) {
        const prox = atual + 1;
        const origDay = (p.data && p.data.split('-')[2]) ? p.data.split('-')[2] : '10';
        const novaDesc = String(p.descricao || '').replace(/\(\d+\/\d+[^)]*\)/, `(${prox}/${total}${prox === total ? ' - Final' : ''})`);
        result.push({
          ...p,
          id: Date.now() + (idOffset++),
          data: `${yNum}-${mNum}-${origDay}`,
          descricao: novaDesc,
          tipo: 'Despesa Parcelada',
          parcelaAtual: prox,
          totalParcelas: total,
          parcela_atual: prox,
          total_parcelas: total,
          ciclo: info.tag,
          status: 'Pendente'
        });
      }
    });

    return result;
  };

  // Carrega ciclos customizados salvos no localStorage (e corrige automaticamente ciclos criados sem Salário)
  try {
    const savedCustomCycles = JSON.parse(localStorage.getItem('ctrlpig_custom_cycles_v1') || '{}');
    if (savedCustomCycles && typeof savedCustomCycles === 'object') {
      let modifiedCustom = false;
      const fallbackSource = window.appCyclesData['out_2026'];
      Object.keys(savedCustomCycles).forEach(ck => {
        const cc = savedCustomCycles[ck];
        if (cc && Array.isArray(cc.transactions)) {
          const hasReceita = cc.transactions.some(t => t && t.tipo === 'Receita');
          if (!hasReceita && fallbackSource && Array.isArray(fallbackSource.transactions)) {
            const fixedIncomes = fallbackSource.transactions.filter(t => t && t.tipo === 'Receita');
            const parts = String(cc.startIso || '2026-11-05').split('-');
            const yNum = parts[0] || '2026';
            const mNum = parts[1] || '11';
            fixedIncomes.forEach((inc, i) => {
              const origDay = (inc.data && inc.data.split('-')[2]) ? inc.data.split('-')[2] : '05';
              cc.transactions.push({
                ...inc,
                id: Date.now() + 500 + i,
                data: `${yNum}-${mNum}-${origDay}`,
                ciclo: cc.tag,
                status: 'Recebido'
              });
            });
            const recSum = cc.transactions.filter(t => t && t.tipo === 'Receita').reduce((s, t) => s + (Number(t.valor) || 0), 0);
            const despSum = cc.transactions.filter(t => t && t.tipo !== 'Receita').reduce((s, t) => s + (Number(t.valor) || 0), 0);
            cc.salario = fallbackSource.salario || recSum;
            cc.totalReceitas = recSum;
            cc.totalDespesas = despSum;
            modifiedCustom = true;
          }
        }
      });
      if (modifiedCustom) {
        try { localStorage.setItem('ctrlpig_custom_cycles_v1', JSON.stringify(savedCustomCycles)); } catch (_) {}
      }
      Object.assign(window.appCyclesData, savedCustomCycles);
    }
    const trashedMap = window.getTrashedCyclesMap();
    Object.keys(trashedMap).forEach(tk => {
      delete window.appCyclesData[tk];
    });
  } catch (e) {}

  window.updateMetrics = function() {
    if (typeof updateDashboard === 'function') updateDashboard();
  };

  // Redirecionamento Garantido para a Página Inicial do Dashboard
  window.navigateToDashboardHome = function() {
    // 1. Fecha modais de ciclos e seletores imediatamente
    ['modalSelectCycle', 'modalCreateNewCycle', 'modalNewCycle', 'modalRenameCycle'].forEach(id => {
      const el = document.getElementById(id);
      if (el) {
        el.classList.add('hidden');
        el.style.setProperty('display', 'none', 'important');
        el.style.zIndex = '';
      }
    });
    if (typeof window.closeCreateNewCycleModal === 'function') window.closeCreateNewCycleModal();
    if (typeof window.closeSelectCycleModal === 'function') window.closeSelectCycleModal();
    if (typeof window.closeNewCycleModal === 'function') window.closeNewCycleModal();

    // 2. Alterna telas para o Dashboard inicial
    if (typeof switchScreen === 'function') switchScreen('dashboard');
    if (typeof window.switchMainTab === 'function') window.switchMainTab('inicio');

    // 3. Atualiza estado ativo do rodapé
    const nav = document.querySelector('nav.bottom-nav');
    if (nav) {
      nav.querySelectorAll('.bottom-nav-item').forEach(b => b.classList.remove('active'));
      const homeTab = document.getElementById('navTab_dashboard') || document.getElementById('btnNav_inicio') || nav.querySelector('.bottom-nav-item');
      if (homeTab) homeTab.classList.add('active');
    }

    // 4. Rola imediatamente para o topo da página do Dashboard
    try {
      window.scrollTo({ top: 0, behavior: 'instant' });
      if (document.documentElement) document.documentElement.scrollTo({ top: 0, behavior: 'instant' });
      if (document.body) document.body.scrollTo({ top: 0, behavior: 'instant' });
      const appCont = document.getElementById('approvedAppContainer');
      if (appCont) appCont.scrollTo({ top: 0, behavior: 'instant' });
    } catch (_) {}
  };

  // 1. Alternância de Ciclo e Recálculo Global Imediato
  window.setActiveCycle = function(cycleKey) {
    if (!window.appCyclesData || !window.appCyclesData[cycleKey]) return;
    window.currentActiveCycleKey = cycleKey;
    localStorage.setItem('ctrlpig_active_cycle', cycleKey);
    
    const cycle = window.appCyclesData[cycleKey];
    currentCycle = cycle.tag || currentCycle;
    localStorage.setItem('financas_active_cycle', currentCycle);
    transactions = Array.isArray(cycle.transactions) ? cycle.transactions : [];
    window.transactions = transactions;

    try {
      if (typeof window.syncGlobalCycleState === 'function') {
        window.syncGlobalCycleState(cycle.tag, transactions);
      }
    } catch (_) {}

    // Atualiza título (Ex: Novembro 2026) e subtítulo (Ex: 05/Nov a 04/Dez) no cabeçalho
    try {
      const heroTitle = document.getElementById('heroCycleTitle');
      const heroTag = document.getElementById('heroCycleTag');
      if (heroTitle) heroTitle.textContent = cycle.name || 'Outubro 2026';
      if (heroTag && typeof window.formatCycleShortSubtitle === 'function') {
        heroTag.textContent = window.formatCycleShortSubtitle(cycle.subtitle || cycle.tag);
      }
    } catch (_) {}

    // Atualiza IMEDIATAMENTE o Card de Saldo Atual, Receitas, Despesas, Dias Restantes, Comprometido e Parcelados
    try { if (typeof updateDashboard === 'function') updateDashboard(); } catch (_) {}
    try { if (typeof window.syncApprovedDesignWithAppData === 'function') window.syncApprovedDesignWithAppData(); } catch (_) {}
    try { if (typeof renderTransactionsTable === 'function') renderTransactionsTable(); } catch (_) {}
    try { if (typeof window.renderApprovedTransactionsList === 'function') window.renderApprovedTransactionsList(); } catch (_) {}
    try { if (typeof updateFoodBudgetWidget === 'function') updateFoodBudgetWidget(); } catch (_) {}
    try { if (typeof renderInstallments === 'function') renderInstallments(); } catch (_) {}
    try { if (typeof renderCyclesList === 'function') renderCyclesList(); } catch (_) {}

    // Fecha modais e navega diretamente para a tela inicial do Dashboard
    if (typeof window.closeSelectCycleModal === 'function') window.closeSelectCycleModal();
    if (typeof window.closeCreateNewCycleModal === 'function') window.closeCreateNewCycleModal();
    if (typeof window.navigateToDashboardHome === 'function') {
      window.navigateToDashboardHome();
    }
    try {
      if (typeof showToastUndo === 'function') {
        const sub = (typeof window.formatCycleShortSubtitle === 'function') ? window.formatCycleShortSubtitle(cycle.subtitle || cycle.tag) : (cycle.subtitle || cycle.tag);
        showToastUndo(`📅 Ciclo ativo: ${cycle.name} (${sub})`, false);
      }
    } catch (_) {}
  };

  window.toggleCyclesTrashSection = function(forceShow) {
    const box = document.getElementById('cyclesTrashCardContainer');
    if (!box) return;
    const show = typeof forceShow === 'boolean' ? forceShow : box.classList.contains('hidden');
    box.classList.toggle('hidden', !show);
    if (show) {
      window.renderCyclesList();
      box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  };

  window.moveCycleToTrash = function(cycleKey) {
    const c = window.appCyclesData[cycleKey];
    if (!c) return;
    const allRemainingKeys = Object.keys(window.appCyclesData).filter(k => k !== cycleKey);
    if (allRemainingKeys.length === 0) {
      if (typeof showToastUndo === 'function') showToastUndo('⚠️ Mantenha pelo menos 1 ciclo ativo no aplicativo.', false);
      return;
    }

    const trashedMap = window.getTrashedCyclesMap();
    trashedMap[cycleKey] = { ...c, deletedAt: new Date().toISOString() };
    window.saveTrashedCyclesMap(trashedMap);

    delete window.appCyclesData[cycleKey];
    try {
      const savedCustom = JSON.parse(localStorage.getItem('ctrlpig_custom_cycles_v1') || '{}');
      if (savedCustom[cycleKey]) {
        delete savedCustom[cycleKey];
        localStorage.setItem('ctrlpig_custom_cycles_v1', JSON.stringify(savedCustom));
      }
    } catch (e) {}

    if (window.currentActiveCycleKey === cycleKey) {
      const nextKey = allRemainingKeys[0];
      window.setActiveCycle(nextKey);
    }

    window.renderCyclesList();
    if (typeof showToastUndo === 'function') {
      showToastUndo(`🗑️ Ciclo "${c.name}" movido para a Lixeira de Ciclos!`, false);
    }
  };

  window.restoreCycleFromTrash = function(cycleKey) {
    const trashedMap = window.getTrashedCyclesMap();
    const restored = trashedMap[cycleKey];
    if (!restored) return;
    delete restored.deletedAt;
    window.appCyclesData[cycleKey] = restored;

    delete trashedMap[cycleKey];
    window.saveTrashedCyclesMap(trashedMap);

    const baseKeys = ['out_2026', 'set_2026', 'ago_2026', 'jul_2026', 'jun_2026'];
    if (!baseKeys.includes(cycleKey)) {
      try {
        const savedCustom = JSON.parse(localStorage.getItem('ctrlpig_custom_cycles_v1') || '{}');
        savedCustom[cycleKey] = restored;
        localStorage.setItem('ctrlpig_custom_cycles_v1', JSON.stringify(savedCustom));
      } catch (e) {}
    }

    window.renderCyclesList();
    if (typeof showToastUndo === 'function') {
      showToastUndo(`♻️ Ciclo "${restored.name}" restaurado com sucesso!`, false);
    }
  };

  window.permanentlyDeleteCycleFromTrash = function(cycleKey) {
    const trashedMap = window.getTrashedCyclesMap();
    if (!trashedMap[cycleKey]) return;
    const name = trashedMap[cycleKey].name || cycleKey;
    delete trashedMap[cycleKey];
    window.saveTrashedCyclesMap(trashedMap);
    window.renderCyclesList();
    if (typeof showToastUndo === 'function') {
      showToastUndo(`Ciclo "${name}" excluído permanentemente.`, false);
    }
  };

  // 2. Renderizar Lista de Ciclos no Modal + Lixeira de Ciclos
  window.renderCyclesList = function() {
    const container = document.getElementById('cyclesListContainer');
    if (!container) return;
    
    const isMaster = typeof isCurrentUserMaster === 'function' ? isCurrentUserMaster() : false;
    const baseKeys = ['out_2026', 'set_2026', 'ago_2026', 'jul_2026', 'jun_2026'];
    const customKeys = Object.keys(window.appCyclesData || {}).filter(k => !baseKeys.includes(k));
    const allKeys = (isMaster ? [...customKeys.reverse(), ...baseKeys] : (customKeys.length > 0 ? [...customKeys.reverse(), 'out_2026'] : ['out_2026'])).filter(k => !!window.appCyclesData[k]);

    let html = '';
    allKeys.forEach(k => {
      const c = window.appCyclesData[k];
      if (!c) return;
      const isCurrent = (k === window.currentActiveCycleKey);
      const txs = Array.isArray(c.transactions) ? c.transactions : [];
      const rec = txs.length > 0 ? txs.filter(t => t.tipo === 'Receita').reduce((s, t) => s + (Number(t.valor) || 0), 0) : (Number(c.totalReceitas) || 0);
      const desp = txs.length > 0 ? txs.filter(t => t.tipo !== 'Receita').reduce((s, t) => s + (Number(t.valor) || 0), 0) : (Number(c.totalDespesas) || 0);
      const shortSub = window.formatCycleShortSubtitle(c.subtitle || c.tag);

      html += `
        <div onclick="setActiveCycle('${k}')" class="p-3.5 rounded-2xl border transition-all cursor-pointer flex items-center justify-between gap-2 ${isCurrent ? 'bg-blue-50/80 border-blue-500 shadow-xs' : 'bg-slate-50 border-slate-200/70 hover:border-blue-300'}">
          <div class="flex items-center gap-3 min-w-0">
            <div class="w-10 h-10 rounded-xl ${isCurrent ? 'bg-blue-600 text-white' : 'bg-slate-200 text-slate-700'} flex items-center justify-center font-black text-sm flex-shrink-0">
              ${isCurrent ? '✓' : '📅'}
            </div>
            <div class="min-w-0">
              <strong class="text-sm font-black ${isCurrent ? 'text-blue-900' : 'text-slate-900'} block leading-tight truncate">${escapeHtml(c.name)}</strong>
              <span class="text-[11px] text-slate-500 font-semibold block mt-0.5">${shortSub}</span>
            </div>
          </div>
          <div class="flex items-center gap-2.5 flex-shrink-0">
            <div class="text-right">
              <span class="text-xs font-black block text-rose-600">- R$ ${desp.toLocaleString('pt-BR', {minimumFractionDigits: 2})}</span>
              <span class="text-[10px] text-emerald-600 font-bold">+ R$ ${rec.toLocaleString('pt-BR', {minimumFractionDigits: 2})}</span>
            </div>
            <button type="button" onclick="event.stopPropagation(); moveCycleToTrash('${k}')" class="w-8 h-8 rounded-xl bg-white hover:bg-rose-50 text-slate-400 hover:text-rose-600 border border-slate-200/80 flex items-center justify-center transition-colors cursor-pointer" title="Mover ciclo para a Lixeira">
              <i data-lucide="trash-2" class="w-3.5 h-3.5"></i>
            </button>
          </div>
        </div>
      `;
    });
    container.innerHTML = html;

    // Atualiza Lixeira de Ciclos
    const trashedMap = window.getTrashedCyclesMap();
    const trashedKeys = Object.keys(trashedMap);
    const trashBadge = document.getElementById('cyclesTrashCountBadge');
    const trashListEl = document.getElementById('cyclesTrashListContainer');
    const trashCardEl = document.getElementById('cyclesTrashCardContainer');

    if (trashBadge) {
      trashBadge.textContent = String(trashedKeys.length);
      trashBadge.classList.toggle('hidden', trashedKeys.length === 0);
    }
    if (trashListEl) {
      if (trashedKeys.length === 0) {
        trashListEl.innerHTML = `<div class="p-3 text-center text-slate-400 text-xs">A lixeira de ciclos está vazia.</div>`;
      } else {
        if (trashCardEl) trashCardEl.classList.remove('hidden');
        trashListEl.innerHTML = trashedKeys.map(tk => {
          const tc = trashedMap[tk];
          const shortSub = window.formatCycleShortSubtitle(tc.subtitle || tc.tag);
          return `
            <div class="p-3 rounded-2xl bg-rose-50/40 border border-rose-200 flex items-center justify-between gap-2">
              <div>
                <strong class="text-xs font-black text-slate-900 block leading-tight">${escapeHtml(tc.name)}</strong>
                <span class="text-[10px] text-slate-500 font-semibold block mt-0.5">${shortSub}</span>
              </div>
              <div class="flex items-center gap-1.5">
                <button type="button" onclick="restoreCycleFromTrash('${tk}')" class="px-3 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-black text-[11px] shadow-2xs cursor-pointer active:scale-95 flex items-center gap-1">
                  <span>♻️ Restaurar</span>
                </button>
                <button type="button" onclick="permanentlyDeleteCycleFromTrash('${tk}')" class="p-1.5 rounded-xl bg-white hover:bg-rose-100 text-rose-600 border border-rose-200 cursor-pointer" title="Excluir definitivamente">
                  ✕
                </button>
              </div>
            </div>
          `;
        }).join('');
      }
    }
    if (window.lucide) lucide.createIcons();
  };

  window.openSelectCycleModal = function() {
    window.ensureModalsOnBody();
    const m = document.getElementById('modalSelectCycle');
    if (m) {
      if (m.parentElement !== document.body) document.body.appendChild(m);
      m.classList.remove('hidden');
      m.style.display = 'flex';
    }
    window.renderCyclesList();
    if (window.lucide) lucide.createIcons();
  };
  window.closeSelectCycleModal = function() {
    const m = document.getElementById('modalSelectCycle');
    if (m) {
      m.classList.add('hidden');
      m.style.setProperty('display', 'none', 'important');
      m.style.zIndex = '';
    }
  };

  // ============================================================================
  // DROPDOWN HERO DO CICLO FINANCEIRO & CRIAÇÃO AUTOMÁTICA DE NOVO CICLO
  // ============================================================================
  window.toggleHeroCycleDropdown = function(e) {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
    }
    const menu = document.getElementById('cycleHeroDropdownMenu');
    const btn = document.getElementById('btnHeroCycleDropdown');
    const chevron = document.getElementById('heroCycleChevron');
    const hero = document.getElementById('fintechAuroraHero');
    const pillWrap = document.getElementById('heroCyclePillWrapper') || btn?.parentElement;
    if (!menu) return;

    const isHidden = menu.classList.contains('hidden');

    if (isHidden) {
      if (hero) hero.style.zIndex = '60';
      if (pillWrap) pillWrap.style.zIndex = '70';
      if (btn) {
        btn.classList.remove('rounded-2xl', 'bg-white/15');
        btn.classList.add('rounded-t-2xl', 'rounded-b-none', 'border-b-0', 'bg-[#0B2144]/95');
      }
      if (chevron) chevron.classList.add('rotate-180');
      window.renderHeroCycleDropdownItems();
      menu.classList.remove('hidden');
      if (window.lucide && typeof lucide.createIcons === 'function') lucide.createIcons();
    } else {
      window.closeHeroCycleDropdown();
    }
  };

  window.closeHeroCycleDropdown = function() {
    const menu = document.getElementById('cycleHeroDropdownMenu');
    const btn = document.getElementById('btnHeroCycleDropdown');
    const chevron = document.getElementById('heroCycleChevron');
    const hero = document.getElementById('fintechAuroraHero');
    const pillWrap = document.getElementById('heroCyclePillWrapper') || btn?.parentElement;

    if (menu) menu.classList.add('hidden');
    if (btn) {
      btn.classList.remove('rounded-t-2xl', 'rounded-b-none', 'border-b-0', 'bg-[#0B2144]/95');
      btn.classList.add('rounded-2xl', 'bg-white/15');
    }
    if (chevron) chevron.classList.remove('rotate-180');
    if (hero) hero.style.zIndex = '';
    if (pillWrap) pillWrap.style.zIndex = '';
  };

  window.renderHeroCycleDropdownItems = function() {
    const container = document.getElementById('cycleHeroDropdownList');
    if (!container) return;

    const activeKey = window.currentActiveCycleKey || 'out_2026';
    const cyclesMap = window.appCyclesData || {};

    const allKeys = Object.keys(cyclesMap);
    allKeys.sort((a, b) => {
      const cA = cyclesMap[a] || {};
      const cB = cyclesMap[b] || {};
      const dA = cA.startIso || (a.includes('out') ? '2026-10-05' : '2026-06-05');
      const dB = cB.startIso || (b.includes('out') ? '2026-10-05' : '2026-06-05');
      return dB.localeCompare(dA);
    });

    container.innerHTML = allKeys.map(k => {
      const c = cyclesMap[k] || {};
      const isActive = (k === activeKey);
      const tag = c.tag || c.subtitle || '';
      return `
        <button type="button" onclick="selectCycleFromDropdown('${k}')" class="w-full text-left px-2 py-1.5 rounded-xl text-xs flex flex-col items-start leading-tight transition-all cursor-pointer ${isActive ? 'bg-white/20 border border-white/25 text-white shadow-xs' : 'text-white/80 hover:bg-white/10 hover:text-white'}">
          <span class="block truncate text-white leading-tight ${isActive ? 'font-black' : 'font-bold'}">${escapeHtml(c.name || k)}</span>
          ${tag ? `<span class="text-[10px] block truncate ${isActive ? 'text-blue-200 font-bold' : 'text-blue-200/70'}">${escapeHtml(tag)}</span>` : ''}
        </button>
      `;
    }).join('');
  };

  window.selectCycleFromDropdown = function(key) {
    window.closeHeroCycleDropdown();
    if (typeof window.setActiveCycle === 'function') {
      window.setActiveCycle(key);
    }
  };

  window.promptCloseOrAdvanceCycle = function(mode) {
    window.closeHeroCycleDropdown();
    window.openCycleAdvancePrompt(mode);
  };

  window.openCycleAdvancePrompt = function(mode) {
    const m = document.getElementById('modalCycleAdvancePrompt');
    if (!m) {
      if (typeof window.openCreateNewCycleModal === 'function') window.openCreateNewCycleModal();
      return;
    }

    const activeKey = window.currentActiveCycleKey || 'out_2026';
    const cyclesMap = window.appCyclesData || {};
    const currentObj = cyclesMap[activeKey] || { name: 'Outubro 2026', tag: '05/Out a 04/Nov', startIso: '2026-10-05', endIso: '2026-11-04' };

    let nextStart = '2026-11-05';
    let nextEnd = '2026-12-04';
    if (typeof window.computeStandardCycleFromDates === 'function') {
      const candidates = [
        ['2026-11-05', '2026-12-04'],
        ['2026-12-05', '2027-01-04'],
        ['2027-01-05', '2027-02-04'],
        ['2027-02-05', '2027-03-04'],
        ['2027-03-05', '2027-04-04']
      ];
      for (const [sIso, eIso] of candidates) {
        const candInfo = window.computeStandardCycleFromDates(sIso, eIso);
        if (!cyclesMap[candInfo.key]) {
          nextStart = sIso;
          nextEnd = eIso;
          break;
        }
      }
    }

    const nextInfo = (typeof window.computeStandardCycleFromDates === 'function')
      ? window.computeStandardCycleFromDates(nextStart, nextEnd)
      : { name: 'Novembro 2026', subtitle: '05/Nov a 04/Dez' };

    const modalTitle = document.getElementById('promptAdvanceModalTitle');
    if (modalTitle) {
      modalTitle.textContent = (mode === 'fechar') ? 'Fechar Ciclo & Iniciar Próximo' : 'Iniciar Próximo Ciclo';
    }

    const currentLabel = document.getElementById('promptCurrentCycleLabel');
    if (currentLabel) {
      currentLabel.textContent = `${currentObj.name || 'Outubro 2026'} (${currentObj.tag || '05/Out a 04/Nov'})`;
    }

    const nextTitle = document.getElementById('promptNextCycleTitle');
    const nextSub = document.getElementById('promptNextCycleSub');
    if (nextTitle) nextTitle.textContent = nextInfo.name;
    if (nextSub) nextSub.textContent = nextInfo.subtitle;

    const sInp = document.getElementById('promptNextStartDate');
    const eInp = document.getElementById('promptNextEndDate');
    if (sInp) sInp.value = nextStart;
    if (eInp) eInp.value = nextEnd;

    const boxCustom = document.getElementById('boxCustomCycleDates');
    if (boxCustom) boxCustom.classList.add('hidden');

    m.classList.remove('hidden');
    m.style.setProperty('display', 'flex', 'important');
    m.style.zIndex = '1000060';
  };

  window.closeCycleAdvancePrompt = function() {
    const m = document.getElementById('modalCycleAdvancePrompt');
    if (m) {
      m.classList.add('hidden');
      m.style.setProperty('display', 'none', 'important');
    }
  };

  window.toggleCustomCycleDatesPrompt = function() {
    const box = document.getElementById('boxCustomCycleDates');
    if (box) box.classList.toggle('hidden');
  };

  window.onPromptCycleDatesChanged = function() {
    const sIso = document.getElementById('promptNextStartDate')?.value || '2026-11-05';
    const eIso = document.getElementById('promptNextEndDate')?.value || '2026-12-04';
    if (typeof window.computeStandardCycleFromDates === 'function') {
      const info = window.computeStandardCycleFromDates(sIso, eIso);
      const nextTitle = document.getElementById('promptNextCycleTitle');
      const nextSub = document.getElementById('promptNextCycleSub');
      if (nextTitle) nextTitle.textContent = info.name;
      if (nextSub) nextSub.textContent = info.subtitle;
    }
  };

  window.confirmAdvanceToNextCycle = function() {
    const sIso = document.getElementById('promptNextStartDate')?.value || '2026-11-05';
    const eIso = document.getElementById('promptNextEndDate')?.value || '2026-12-04';

    const sEl = document.getElementById('inputStandardCycleStartDate');
    const eEl = document.getElementById('inputStandardCycleEndDate');
    if (sEl) sEl.value = sIso;
    if (eEl) eEl.value = eIso;

    window.closeCycleAdvancePrompt();

    if (typeof window.handleSaveNewCycle === 'function') {
      window.handleSaveNewCycle({ preventDefault: () => {} });
    }
  };

  document.addEventListener('click', function(e) {
    const menu = document.getElementById('cycleHeroDropdownMenu');
    const btn = document.getElementById('btnHeroCycleDropdown');
    if (menu && !menu.classList.contains('hidden')) {
      if (!menu.contains(e.target) && !btn?.contains(e.target)) {
        window.closeHeroCycleDropdown();
      }
    }
  });

  // Criar Novo Ciclo Padronizado
  window.openCreateNewCycleModal = function() {
    window.ensureModalsOnBody();
    const m = document.getElementById('modalCreateNewCycle');
    if (m) {
      if (m.parentElement !== document.body) document.body.appendChild(m);
      m.classList.remove('hidden');
      m.style.setProperty('display', 'flex', 'important');
      m.style.zIndex = '1000000';
      // Sugere automaticamente o próximo mês sequencial ainda não criado
      const startEl = document.getElementById('inputStandardCycleStartDate');
      const endEl = document.getElementById('inputStandardCycleEndDate');
      if (startEl && endEl && window.appCyclesData && typeof window.computeStandardCycleFromDates === 'function') {
        const candidates = [
          ['2026-11-05', '2026-12-04'],
          ['2026-12-05', '2027-01-04'],
          ['2027-01-05', '2027-02-04'],
          ['2027-02-05', '2027-03-04'],
          ['2027-03-05', '2027-04-04']
        ];
        for (const [sIso, eIso] of candidates) {
          const candInfo = window.computeStandardCycleFromDates(sIso, eIso);
          if (!window.appCyclesData[candInfo.key]) {
            startEl.value = sIso;
            endEl.value = eIso;
            break;
          }
        }
      }
      window.updateStandardCyclePreview();
    }
  };
  window.closeCreateNewCycleModal = function() {
    const m = document.getElementById('modalCreateNewCycle');
    if (m) {
      m.classList.add('hidden');
      m.style.setProperty('display', 'none', 'important');
      m.style.zIndex = '';
    }
  };
  window.handleSaveNewCycle = function(e) {
    if (e && typeof e.preventDefault === 'function') e.preventDefault();
    
    // Fecha e oculta IMEDIATAMENTE ambos os modais (Criação e Seleção de Ciclos)
    const mCreate = document.getElementById('modalCreateNewCycle');
    if (mCreate) {
      mCreate.classList.add('hidden');
      mCreate.style.setProperty('display', 'none', 'important');
      mCreate.style.zIndex = '';
    }
    const mSelect = document.getElementById('modalSelectCycle');
    if (mSelect) {
      mSelect.classList.add('hidden');
      mSelect.style.setProperty('display', 'none', 'important');
      mSelect.style.zIndex = '';
    }
    if (typeof window.closeCreateNewCycleModal === 'function') window.closeCreateNewCycleModal();
    if (typeof window.closeSelectCycleModal === 'function') window.closeSelectCycleModal();

    const startEl = document.getElementById('inputStandardCycleStartDate');
    const endEl = document.getElementById('inputStandardCycleEndDate');
    const copyFixas = document.getElementById('checkNewCycleCopyFixas')?.checked !== false;

    const startIso = startEl ? startEl.value : '2026-11-05';
    const endIso = endEl ? endEl.value : '2026-12-04';
    const info = (typeof window.computeStandardCycleFromDates === 'function')
      ? window.computeStandardCycleFromDates(startIso, endIso)
      : { key: 'nov_2026', name: 'Novembro 2026', subtitle: '05/Nov a 04/Dez', tag: '05/Nov a 04/Dez' };

    // Busca o ciclo anterior como referência (ciclo ativo ou Outubro 2026 'out_2026')
    const prevCycle = (window.appCyclesData && window.appCyclesData[window.currentActiveCycleKey])
      || (window.appCyclesData && window.appCyclesData['out_2026'])
      || null;
    const prevTxs = (prevCycle && Array.isArray(prevCycle.transactions) && prevCycle.transactions.length > 0)
      ? prevCycle.transactions
      : (Array.isArray(window.transactions) ? window.transactions : []);

    let newTxs = [];
    if (copyFixas && typeof window.buildRecurringTransactionsForCycle === 'function') {
      try {
        newTxs = window.buildRecurringTransactionsForCycle(prevTxs, prevCycle, info);
      } catch (errRec) {
        console.warn('Erro ao construir transações recorrentes:', errRec);
      }
    }

    const totalRec = newTxs.filter(t => t.tipo === 'Receita').reduce((s, t) => s + (Number(t.valor) || 0), 0);
    const totalSalario = newTxs.filter(t => t.tipo === 'Receita' && /sal[aá]rio/i.test(`${t.categoria || ''} ${t.descricao || ''}`)).reduce((s, t) => s + (Number(t.valor) || 0), 0);
    const totalExtras = Math.max(0, totalRec - totalSalario);
    const totalDesp = newTxs.filter(t => t.tipo !== 'Receita').reduce((s, t) => s + (Number(t.valor) || 0), 0);

    if (!window.appCyclesData) window.appCyclesData = {};
    window.appCyclesData[info.key] = {
      key: info.key,
      name: info.name,
      subtitle: info.subtitle,
      tag: info.tag,
      startIso: startIso,
      endIso: endIso,
      salario: totalSalario || totalRec,
      extras: totalExtras,
      totalReceitas: totalRec,
      totalDespesas: totalDesp,
      transactions: newTxs
    };

    try {
      const savedCustom = JSON.parse(localStorage.getItem('ctrlpig_custom_cycles_v1') || '{}');
      savedCustom[info.key] = window.appCyclesData[info.key];
      localStorage.setItem('ctrlpig_custom_cycles_v1', JSON.stringify(savedCustom));
    } catch (err) {}

    // Ativa o novo ciclo e recálculos com segurança
    try {
      window.setActiveCycle(info.key);
    } catch (errAct) {
      console.warn('Erro ao definir ciclo ativo:', errAct);
    }

    // Retorna DIRETAMENTE para a página inicial do Dashboard
    if (typeof window.navigateToDashboardHome === 'function') {
      window.navigateToDashboardHome();
    }
  };

  // 3. Olhinho: Alternância de Ícones Eye / Eye-Off e Ocultação EXCLUSIVA do Card Saldo Atual
  