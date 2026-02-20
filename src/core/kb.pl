% ==========================
% AgriKnow - Knowledge Base
% ==========================

% Colture disponibili (5)
crop(rice).
crop(maize).
crop(chickpea).
crop(lentil).
crop(tea).

% Requisiti di suolo principali
requires_soil(rice, clay).
requires_soil(maize, loam).
requires_soil(chickpea, sandy_loam).
requires_soil(lentil, loam).
requires_soil(tea, acidic_loam).

% Famiglie biologiche (per incompatibilità tassonomica)
belongs_to_family(rice, poaceae).
belongs_to_family(maize, poaceae).
belongs_to_family(chickpea, fabaceae).
belongs_to_family(lentil, fabaceae).
belongs_to_family(tea, theaceae).

% Domanda di azoto
nitrogen_demand(rice, high).
nitrogen_demand(maize, high).
nitrogen_demand(chickpea, medium).
nitrogen_demand(lentil, medium).
nitrogen_demand(tea, high).

% Antagonismi noti (allelopatia) - fatti espliciti
allelopathic(rice, tea).
allelopathic(tea, rice).

% ======================================
% Regole inferenziali di incompatibilità
% ======================================

% Esaurimento stesso nutriente (alto consumo di azoto)
deplete_same_nutrient(CropA, CropB) :-
    nitrogen_demand(CropA, high),
    nitrogen_demand(CropB, high),
    CropA \= CropB.

% Incompatibilità tassonomica (stessa famiglia)
incompatible(CropA, CropB) :-
    belongs_to_family(CropA, Family),
    belongs_to_family(CropB, Family),
    CropA \= CropB.

% Incompatibilità per esaurimento nutrienti
incompatible(CropA, CropB) :-
    deplete_same_nutrient(CropA, CropB).

% Incompatibilità per antagonismo chimico
incompatible(CropA, CropB) :-
    allelopathic(CropA, CropB).
