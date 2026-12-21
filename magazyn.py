# -*- coding: utf-8 -*-
import random
import pandas as pd

def generuj_towary(seed=42):
    """Generuje powtarzalną listę 6-8 towarów spożywczych."""
    rng = random.Random(seed)
    przykladowe_nazwy = [
        "Chleb", "Mleko", "Masło", "Ser żółty", 
        "Szynka", "Jaja", "Mąka", "Cukier"
    ]
    
    dane = []
    for nazwa in przykladowe_nazwy:
        dane.append({
            "nazwa": nazwa,
            "liczba": rng.randint(5, 50)
        })
        
    return pd.DataFrame(dane)

def przyjecie(df, nazwa, n):
    """Zwraca nowy DataFrame po przyjęciu dostawy."""
    nowy_df = df.copy()
    n = int(n)
    
    maska = nowy_df["nazwa"].str.lower() == nazwa.strip().lower()
    
    if maska.any():
        idx = nowy_df[maska].index[0]
        nowy_df.loc[idx, "liczba"] += n
    else:
        nowy_towar = pd.DataFrame([{"nazwa": nazwa.strip(), "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_towar], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    """Zwraca nowy DataFrame po wydaniu towaru lub zgłasza ValueError."""
    nowy_df = df.copy()
    n = int(n)
    
    maska = nowy_df["nazwa"].str.lower() == nazwa.strip().lower()
    
    if not maska.any():
        raise ValueError(f"Towaru '{nazwa}' nie ma w magazynie.")
        
    idx = nowy_df[maska].index[0]
    aktualny_stan = nowy_df.loc[idx, "liczba"]
    
    if aktualny_stan < n:
        raise ValueError(f"Brak wystarczającej ilości towaru '{nazwa}'. Dostępne: {aktualny_stan}, żądano: {n}.")
        
    nowy_df.loc[idx, "liczba"] -= n
    return nowy_df

def wyszukaj_towary(df, fraza):
    """Dodatkowa funkcja filtrująca towary zawierające podaną frazę."""
    if not fraza.strip():
        return df
    return df[df["nazwa"].str.contains(fraza.strip(), case=False)]
