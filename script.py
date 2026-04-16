#!/usr/bin/env python3

from astropy.table import Table
from collections import Counter 
from astropy.stats import histogram
import matplotlib.pyplot as plt
import numpy as np
import argparse

### Test argparse
#1 hist nb barcode et peak



def hist_bcode_peak(data, output_dir):    

    bins_allcycle = np.histogram_bin_edges(data['peak'], bins=30)
        
  ## Boucle 1: nombre de cycles par plot

    ncycles_byplot = 20
    cycles = sorted(set(data['Barcode #']))         ### liste des cycles
    n = len(cycles)
    
    counter_fig = 1
    
    # Bins communs pour tous les plots
    
    for start in range (0, n, ncycles_byplot) : 
            cyclebyplot = cycles[start:start+ncycles_byplot]

            counts = []
            mean_peaks = []
        
            for cycle in cyclebyplot:
                mask = data['Barcode #'] == cycle
                counts.append(len(data['peak'][mask]))
                mean_peaks.append(np.mean(data['peak'][mask]))

                
            # Création de la figure
            fig, ax1 = plt.subplots(figsize=(10,5))                              # création de la figure

            x = np.arange(len(cyclebyplot))
            
            # Axe principal : histogramme du nombre de barcodes
            ax1.bar(x, counts, color='#4C72B0', edgecolor='black')
            ax1.set_xlabel('Cycle')
            ax1.set_ylabel('Nb of barcodes', color='#4C72B0')
            ax1.tick_params(axis='y', labelcolor='#4C72B0')
            ax1.set_xticks(x)
            ax1.set_xticklabels(cyclebyplot, rotation=45)
            
            # Second axe : moyenne de peak
            ax2 = ax1.twinx()                                                   # crée un second axe y
            ax2.plot(x, mean_peaks, color='#8C001A', marker='o')
            ax2.set_ylabel('Peak mean', color='#8C001A')
            ax2.tick_params(axis='y', labelcolor='#8C001A')

            filename = os.path.join(output_dir, f"hist_nbarcodes_peakmean_{counter_fig}.png")
            plt.savefig(filename)
            plt.close()
            print(f"hist_bcode_peak save : {counter_fig}")
            counter_fig += 1  


# Hist : evolution peak intensity

def hist_peak(data, output_dir): 

    bins_allcycle = np.histogram_bin_edges(data['peak'], bins=30)

    cycle_unique = sorted(set(data['Barcode #']))        # donne une liste de tout les cycles unique
    n = len(cycle_unique)                                # compte le nombre de cycles unique
    
    
    ncols = 5
    max_rows_per_fig = 5                                 # maximum de ligne par figure
    max_plots_per_fig = ncols * max_rows_per_fig         # maximum de de par fig
    counter_fig = 1                                      # compteur pour les figures (nommer fichier finaux)


    ## Boucle 1 : crée les figures qui contiendront les subplot (crée des paquets de 25 figures)
    

    for start in range(0, n, max_plots_per_fig):

        subset_cycles = cycle_unique[start:start + max_plots_per_fig]     # subset_cycle va contenir la sous liste des cycle pour la figure en cours
        n_sub = len(subset_cycles)                                        # nombre de cycles dans cette tranche (utilisé pour calculer ls ligne et supprimer les axes vides
                                                                   
    
     # calcul du nombre de lignes pour cette figure
        nrows = n_sub // ncols                                            # calcule le nombre de ligne complète (ou il y a bien 5 cycle 
        if n_sub % ncols != 0:                                            # calcule le nombre de figures en trop pour la ligne
         nrows += 1                                                     

          
     # Si un seul cycle
        if n_sub == 1:
            axes = [axes]                                                 # Si un seul cycle, axes est considéré comme objet 
                                                                          # on le transforme en liste pour que la boucle fonctionne
        
     # mise en place de la figure pour la tranche de cycle en cours

        fig, axes = plt.subplots(nrows, ncols,
                                 figsize=(4*ncols, 4*nrows),
                                 sharey=True)


     ## Sous boucle 1 : mise en place de la sous figure (cycle unique)

        axes = axes.flatten()                                           # flatten() transforme un array 2D en une seule liste 1D.si la liste est en 2D la boucle 

        for ax, cycle in zip(axes, subset_cycles):                      # zip associe chaque axes à un cycle, la bouche va faire un tour par graphique/cycle
            mask = data['Barcode #'] == cycle                           # axes c'est la liste de tous les graphiques crée par plt.subplots
            peak_cycle = data['peak'][mask]                             # ax c'est un graphique à la fois dans la boucle qui va afficher le plot correspondant au cycle
            hist, bins = np.histogram(peak_cycle, bins=30)

            ax.bar(bins[:-1], hist,
               width=bins[1]-bins[0],
               edgecolor='black',
               color='#C73E1D')

            ax.set_title(f"Cycle {cycle}")

    # supprimer axes vides
        for i in range(n_sub, len(axes)):       #
            fig.delaxes(axes[i])                

        axes[0].set_ylabel("Counts")
        
        # Index du subplot de la dernière ligne, première colonne
        last_row_first_col = (nrows - 1) * ncols
        if last_row_first_col < n_sub:
            axes[last_row_first_col].set_xlabel("Peak intensity")

        filename = os.path.join(output_dir, f"Hist_peak_intensity{counter_fig}.png")
        plt.savefig(filename)
        plt.close()
        print(f"hist_peak save: {counter_fig}") 

        counter_fig += 1  




def main():
    parser = argparse.ArgumentParser(description="Histogram of peak intensity and number of barcodes by cycles (se placer dans le dossier localize_3d)")

    parser.add_argument(                                                       
        "-f", "--file", default="localizations_3D_barcode.dat",
        help="Nom du fichier .csv (par defaut 'localizations_3D_barcode.dat')"
    )
    

    parser.add_argument(                                                     
        "-o", "--output", default=".",
        help="Dossier où enregistrer les figures (par défaut le dossier courant)"
    )

    args = parser.parse_args()      

    table = Table.read(args.file, format ='ascii')  

    hist_bcode_peak(data=table, output_dir=args.output)
    hist_peak(data = table, output_dir=args.output)                                                                    
if __name__ == "__main__":                                                            
    main()
