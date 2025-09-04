import tkinter as tk
from tkinter import messagebox
from experta import *
from PIL import Image, ImageTk
class symptomes(Fact):
    pass
class DiagnosticPanneOrdinateur(KnowledgeEngine):
    def __init__(self, app):
        super().__init__()
        self.app = app

    @Rule(symptomes(symptome="pas_de_demarrage"))
    def pas_de_demarrage(self):
        self.app.display_question("Y-a-t-il une alimentation dans l'unité centrale ?",["oui", "non"],self.reponse_pas_de_demarrage)
    def reponse_pas_de_demarrage(self, reponse):
        if reponse=="oui":
            self.declare(Fact(probleme_al=False))
        else:
            self.declare(Fact(probleme_al=True))
        self.run()

    @Rule(symptomes(symptome="pas_de_demarrage"),Fact(probleme_al=True))
    def probleme_al(self):
        self.app.display_question("verifier l état de cable d'alimentation :\t",["défectueux","n'est pas branché","branché"],self.reponse_probleme_al)
    def reponse_probleme_al(self, reponse):
        if reponse=="défectueux":
            self.declare(Fact(etat_cable_alim="défectueux"))
        if reponse=="n'est pas branché":
            self.declare(Fact(etat_cable_alim="n'est pas branché"))
        if reponse=="branché":
            self.declare(Fact(etat_cable_alim="branché"))
        self.run()

    @Rule(symptomes(symptome="pas_de_demarrage"),Fact(probleme_al=True),Fact(etat_cable_alim="défectueux"))
    def cable_alim_defectueux(self):
        messagebox.showinfo("Conclusion","Problème : câble d'alimentation défectueux.\nSolution : Remplacez-le et essayez à nouveau.")
        self.app.quit()

    @Rule(symptomes(symptome="pas_de_demarrage"),Fact(probleme_al=True),Fact(etat_cable_alim="n'est pas branché"))
    def cable_alim_pas_branche(self):
        messagebox.showinfo("Conclusion","Problème : câble d'alimentation non branché.\nSolution : Rebranchez-le et essayez à nouveau.")
        self.app.quit()

    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=True), Fact(etat_cable_alim="branché"))
    def cable_alim_branche(self):
        self.app.display_question("Le bouton d'alimentation fonctionne-t-il :",["oui","non"],self.reponse_cable_alim_branche)
    def reponse_cable_alim_branche(self, reponse):
        if reponse=="oui":
            self.declare(Fact(probleme_bt_alim=False))
        else:
            self.declare(Fact(probleme_bt_alim=True))
        self.run()
#resulta messagebox
    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=True), Fact(etat_cable_alim="branché"),Fact(probleme_bt_alim=True))
    def probleme_bt_alim_défectueux(self):
        messagebox.showinfo("Conclusion","Problème : bouton d'alimentation défectueux.\nSolution : Remplacer le bouton d'alimentation.")
        self.app.quit()

    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=True), Fact(etat_cable_alim="branché"),Fact(probleme_bt_alim=False))
    def probleme_bt_alim_intacte(self):
        self.app.display_question("verifier si Le voyant de l'alimentation \ns'allume-t-il sur l'ordinateur ou le boîtier",["oui","non"],self.reponse_probleme_bt_alim_intacte)
    def reponse_probleme_bt_alim_intacte(self, reponse):
        if reponse=="oui":
            self.declare(Fact(probleme_voy_alim=False))
        if reponse=="non":
            self.declare(Fact(probleme_voy_alim=True))
        self.run()

    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=True), Fact(etat_cable_alim="branché"),Fact(probleme_bt_alim=False), Fact(probleme_voy_alim=True))
    def probleme_boite_alimentation(self):
        messagebox.showinfo("Conclusion","Problème : il y a un Problème dans la boite d’alimentation .\nSolution :  il faut le remplacer.")
        self.app.quit()

    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=True), Fact(etat_cable_alim="branché"),Fact(probleme_bt_alim=False),Fact(probleme_voy_alim=False))
    def probleme_carte_mere(self):
        messagebox.showinfo("Conclusion","Problème : il y a un probleme dans la carte mère.\nSolution : consulte un expert.")
        self.app.quit()

    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=False))
    def probleme_affichage(self):
        self.app.display_question("Vérifiez le câble d'alimentation de l'écran et le câble vidéo:",["intacte","défectueux","n'est pas branché"],self.reponse_probleme_affichage)
    def reponse_probleme_affichage(self, reponse):
        if reponse=="intacte":
            self.declare(Fact(etat_cable_vid="intacte"))
        if reponse=="défectueux":
            self.declare(Fact(etat_cable_vid="défectueux"))
        if reponse=="branche":
            self.declare(Fact(etat_cable_vid="n'est pas branché"))
        self.run()

    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=False),Fact(etat_cable_vid="intacte"))
    def probleme_catre_graph(self):
        messagebox.showinfo("Conclusion","Problème : Probleme : il y a un probleme dans le carte grapheique.\nSolution : consulte un expert.")
        self.app.quit()

    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=False), Fact(etat_cable_vid="défectueux"))
    def probleme_cable_vid(self):
        messagebox.showinfo("Conclusion","Problème : Probleme : il y a un probleme dans le cable video .\nSolution : remplacez-le et essayez à nouveau.")
        self.app.quit()


    @Rule(symptomes(symptome="pas_de_demarrage"), Fact(probleme_al=False), Fact(etat_cable_vid="n'est pas branché"))
    def probleme_cable_debrancher(self):
        messagebox.showinfo("Conclusion","Problème: le cable video est debranché .\nSolution : Rebranchez-le et essayez à nouveau.")
        self.app.quit()



#-----------------------------------------------------------------------------------------------------------------

    @Rule(symptomes(symptome="demarre_avec_lenteur"))
    def demarre_lenteur(self):
        self.app.display_question("c'est quoi le problème exacte ",["Mal fonctionnement de périphérique","Le système d'exploitation ne démarre pas","L'ordinateur fonctionne mais présente des lenteurs","présence de bruit au cours de fonctionnement","surchauffage de l'ordinateur"],self.reponse_demarre_lente)
    def reponse_demarre_lente(self, reponse):
        if reponse== "Mal fonctionnement de périphérique" :
            self.declare(Fact(probleme_peref=True))
        if reponse== "Le système d'exploitation ne démarre pas":
            self.declare(Fact(probleme_sys_explo=True))
        if reponse == "L'ordinateur fonctionne mais présente des lenteurs":
            self.declare(Fact(probleme_lenteur=True))
        if reponse=="présence de bruit au cours de fonctionnement":
            self.declare(Fact(probleme_bruit=True))
        if reponse=="surchauffage de l'ordinateur":
            self.declare(Fact(probleme_sur_chof=True))
        self.run()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_sur_chof=True))
    def prob_sur_chof(self):
        self.app.display_question("D'ou provient le surchauffage de l'ordinateur ?",["dysfonctionnement de système de refroidissement","problème circulation d'air dans la boitier","mauvaise environnement extérieur"],self.reponse_surchof)
    def reponse_surchof(self, reponse):
        if reponse=="dysfonctionnement de système de refroidissement":
            self.declare(Fact(probleme_sys_ref=True))
        if reponse=="problème circulation d'air dans la boitier":
            self.declare(Fact(probleme_cir_aire=True))
        if reponse =="mauvaise environnement extérieur":
            self.declare(Fact(probleme_env_ext=False))
        self.run()


    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_sur_chof=True),Fact(probleme_sys_ref=True))
    def prob_sys_ref(self):
        messagebox.showinfo("Conclusion","Problème: Panne dans le systéme de refroidissement CPU .\nSolution : changer le radiateur et la pâte thermique.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_sur_chof=True), Fact(probleme_cir_aire=True))
    def prob_cir_air(self):
        messagebox.showinfo("Conclusion","Problème: Panne de circulation de l'air dans le boitier .\nSolution : ajouter des ventilateurs de boitier.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_sur_chof=True),Fact(probleme_env_ext=False))
    def prob_env_ext(self):
        messagebox.showinfo("Conclusion","Problème: mauvaise environnement extérieur .\nSolution : assurer-vous que la place ou se trouve l'ordinateur n'est pas chaude.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_bruit=True))
    def prob_bruit(self):
        self.app.display_question("D'ou provient le bruit ?",["ventilateur","carte graphique","Haut parleur interne"],self.reponse_bruit)
    def reponse_bruit(self, reponse):
        if reponse=="ventilateur":
                self.declare(Fact(probleme_ventulateur=True))
        if reponse=="carte graphique":
                self.declare(Fact(probleme_carte_graphique=True))
        if reponse=="Haut parleur interne":
                self.declare(Fact(probleme_haut_parleur_interne=True))
        self.run()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_bruit=True),Fact(probleme_ventulateur=True))
    def prob_solu_vent(self):
        messagebox.showinfo("Conclusion","Problème: Panne ventilateur .\nSolution : essayer de le dépoussiérer ou le remplacer.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_bruit=True),Fact(probleme_carte_graphique=True))
    def prob_solu_cart_graphe(self):
        messagebox.showinfo("Conclusion","Problème: Panne carte graphique .\nSolution : essayer de le dépoussiérer ou le remplacer.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_bruit=True), Fact(probleme_haut_parleur_interne=True))
    def prob_solu_haut_par(self):
        messagebox.showinfo("Conclusion","Problème: Panne Haut parleur interne .\nSolution : réinstaller  ou le remplacer.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"),Fact(probleme_peref=True))
    def prob_perf(self):
        self.app.display_question("Vérifier si Le pilote du périphérique est à jour :",["oui","non"],self.reponse_prob_perf)
    def reponse_prob_perf(self, reponse):
        if reponse == "oui" :
            self.declare(Fact(probleme_peref_update=True))
        else:
            self.declare(Fact(probleme_peref_update=False))
        self.run()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_peref=True),Fact(probleme_peref_update=False))
    def prob_perf_update (self):
        messagebox.showinfo("Conclusion","Problème : le perepherique n'est pas à jour   .\nSolution : Mettez à jour le pilote.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_peref=True), Fact(probleme_peref_update=True))
    def prob_perf_defe(self):
        messagebox.showinfo("Conclusion","Problème : le pérephérique est défectueux   .\nSolution : Le périphérique est défectueux il faut le remplacer.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_sys_explo=True))
    def prob_sys_exploit(self):
        self.app.display_question("vérifier le disque dur est-il bien connecté :\t",["oui","non"],self.reponse_prob_sys_explo)
    def reponse_prob_sys_explo(self, reponse):
        if reponse=="oui":
            self.declare(Fact(disque_connecte=True))
        else:
            self.declare(Fact(disque_connecte=False))
        self.run()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_sys_explo=True),Fact(disque_connecte=True))
    def prob_boot(self):
        messagebox.showinfo("Conclusion","Problème : problème au cour de boot   .\nSolution : Démarrez depuis un support externe (USB, CD) pour réparer ou réinstaller l'OS.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_sys_explo=True), Fact(disque_connecte=False))
    def prob_conn_disque_dure(self):
        messagebox.showinfo("Conclusion","Problème : le disque dure est n'est pas connecte   .\nSolution : Reconnectez le disque dur ou essayez un autre câble sata.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"),Fact(probleme_lenteur=True))
    def prob_lenteur(self):
        self.app.display_question("vérifier si il y a une utilisation élevée \nde la RAM ou du CPU:\t",["oui","non"],self.reponse_prob_lenteur)
    def reponse_prob_lenteur(self, reponse):
        if reponse=="oui":
            self.declare(Fact(probleme_application=True))
        else:
            self.declare(Fact(probleme_application=False))
        self.run()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True),Fact(probleme_application=True))
    def prob_app(self):
        messagebox.showinfo("Conclusion","Problème : il y a une utilisation élevée de la RAM ou du CPU   .\nSolution :  Fermez ces programmes ou désinstallez-les.")
        self.app.quit()


    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True), Fact(probleme_application=False))
    def prob_RAM(self):
        self.app.display_question("Vérifie la RAM : Si la barrette est défectueuse\n ou il y a un manque de RAM:\t",["la barrette est défectueuse","il y a un manque de RAM","la RAM est intacte"],self.reponse_prob_RAM)
    def reponse_prob_RAM(self, reponse):
        if reponse=="la barrette est défectueuse":
            self.declare(Fact(probleme_barrette_défectueuse=True))
        if reponse=="il y a un manque de RAM":
            self.declare(Fact(probleme_manque_RAM=True))
        if reponse=="la RAM est intacte":
            self.declare(Fact(RAM_intacte=True))
        self.run()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True), Fact(probleme_application=False),Fact(probleme_barrette_défectueuse=True))
    def prob_barrette_defectueuse(self):
        messagebox.showinfo("Conclusion","Problème : la barrette est défectueuse .\nSolution :  remplacez-la et essayez à nouveau.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True), Fact(probleme_application=False),Fact(probleme_manque_RAM=True))
    def prob_manque_RAM(self):
        messagebox.showinfo("Conclusion","Problème : il y a un manque de RAM .\nSolution :  Ajoutez de la RAM si nécessaire.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True), Fact(probleme_application=False),Fact(RAM_intacte=True))
    def prob_disque_dure(self):
        self.app.display_question("Vérifier si  Le disque dur est  plein ou défaillant :",["défaillant","plein","autre problème"],self.reponse_prob_disque_dure)
    def reponse_prob_disque_dure(self, reponse):
        if reponse=="défaillant":
            self.declare(Fact(probleme_disque_défaillant=True))
        if reponse =="plein":
            self.declare(Fact(probleme_disque_défaillant=False))
        if reponse =="autre problème":
            self.declare(Fact(autre_probleme=True))
        self.run()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True),Fact(probleme_application=False), Fact(RAM_intacte=True),Fact(probleme_disque_défaillant=True))
    def prob_disque_deff(self):
        messagebox.showinfo("Conclusion","Problème :Le disque dur est  défaillant .\nSolution :  il faut le remplacer.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True), Fact(probleme_application=False),Fact(RAM_intacte=True), Fact(probleme_disque_défaillant=False))
    def prob_disque_plein(self):
        messagebox.showinfo("Conclusion","Problème :Le disque dur est  plien .\nSolution :Libérez de l'espace disque en supprimant les fichiers inutiles ou effectuez une défragmentation.")
        self.app.quit()

    @Rule(symptomes(symptome="demarre_avec_lenteur"), Fact(probleme_lenteur=True), Fact(probleme_application=False),Fact(RAM_intacte=True),Fact(autre_probleme=True))
    def autre_prob(self):
        messagebox.showinfo("Conclusion", "aucune idée pour le moment .\nSolution : consulter un expert.")
        self.app.quit()


class Application:
    def __init__(self, master):
        self.master = master
        master.resizable(False, False)


        self.master.geometry("500x350")  # Définissez la taille de la fenêtre selon vos besoins
        self.master.update()  # Assurez-vous que la taille de la fenêtre est appliquée

        # Charger les frames du GIF et les redimensionner
        self.frames = []
        self.load_frames("bg.gif")

        self.frame_index = 0

        # Label pour afficher l'animation en arrière-plan
        self.background_label = tk.Label(master)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Lancer l'animation
        self.update_background()


        master.title("Diagnostic de Panne d'Ordinateur")

        # Widget d'affichage de question
        self.question_label = tk.Label(master,text="Bienvenue dans le système expert de diagnostic\n quel est votre problème ?",font=("Arial", 14),bg="#8A50FE",fg="white")
        self.question_label.place(relx=0.5, rely=0.1, anchor="n")

        # Variable pour les boutons radio
        self.response_var = tk.StringVar()
        self.radio_buttons = []

        # Bouton de validation de réponse
        self.submit_button = tk.Button(master, text="Valider", command=self.submit_response,font=("Arial", 14),bg="#8A50FE",fg="white")
        self.submit_button.place(relx=0.5, rely=0.75, anchor="n")
        rb = tk.Radiobutton(self.master, text="L'ordinateur ne demarre pas", variable=self.response_var,value="pas_de_demarrage",font=("Arial", 12),bg="#8A50FE",fg="white",selectcolor="black")
        rb.place(relx=0.2, rely=0.52, anchor="w")
        self.radio_buttons.append(rb)
        rb1 = tk.Radiobutton(self.master, text="L'ordinateur démarre avec des probleme ", variable=self.response_var,value="demarre_avec_lenteur",font=("Arial", 12),bg="#8A50FE",fg="white",selectcolor="black")
        rb1.place(relx=0.2, rely=0.42, anchor="w")
        self.radio_buttons.append(rb1)
        # Créer et lancer le moteur de diagnostic
        self.engine = DiagnosticPanneOrdinateur(self)
        self.engine.reset()
        self.engine.run()

    def load_frames(self, gif_path):
        # Charger l'image et obtenir le nombre de frames
        gif = Image.open(gif_path)
        for i in range(gif.n_frames):
            gif.seek(i)

            # Redimensionner la frame à la taille de la fenêtre
            frame = gif.copy().convert("RGBA")
            frame = frame.resize((self.master.winfo_width(), self.master.winfo_height()), Image.LANCZOS)
            frame = ImageTk.PhotoImage(frame)
            self.frames.append(frame)

    def update_background(self):
        # Afficher la frame actuelle
        frame = self.frames[self.frame_index]
        self.background_label.configure(image=frame)

        # Avancer vers la prochaine frame
        self.frame_index = (self.frame_index + 1) % len(self.frames)

        # Rappeler cette fonction pour créer une animation
        self.master.after(50, self.update_background)

    def display_question(self, question, options, callback):
        # Mettre à jour l'étiquette de question
        self.question_label.config(text=question)
        self.response_var.set(None)  # Réinitialiser la variable des réponses

        # Effacer les anciens boutons radio
        for rb in self.radio_buttons:
            rb.destroy()
            i=0
        self.radio_buttons = []

        # Créer de nouveaux boutons radio pour les options de réponse
        for option in options:
            i+=0.08
            rb = tk.Radiobutton(self.master, text=option, variable=self.response_var, value=option,font=("Arial", 12),bg="#8A50FE",fg="white",selectcolor="black" )
            rb.place(relx=0.2, rely=0.25+i, anchor="w")
            self.radio_buttons.append(rb)

        # Sauvegarder le callback pour traitement de réponse
        self.current_callback = callback

    def submit_response(self):
        response = self.response_var.get()
        print(response)
        if response=="pas_de_demarrage":
            self.engine.declare(symptomes(symptome="pas_de_demarrage"))
            self.engine.run()
        if response=="demarre_avec_lenteur":
            self.engine.declare(symptomes(symptome="demarre_avec_lenteur"))
            self.engine.run()
        else :
            self.current_callback(response)


    def quit(self):
        self.master.quit()


if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()