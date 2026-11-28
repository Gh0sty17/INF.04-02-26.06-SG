using System.Collections.ObjectModel;

namespace notatki2;

public class Notatka
{
    public string Tytul { get; set; } = string.Empty;
    public string Tresc { get; set; } = string.Empty;
    public bool Wazna { get; set; }
    public DateTime DataDodania { get; set; }

    public Notatka(string tytul, string tresc, bool wazna = false)
    {
        Tytul = tytul;
        Tresc = tresc;
        Wazna = wazna;
        DataDodania = DateTime.Now;
    }
}

public partial class MainPage : ContentPage
{
    public ObservableCollection<Notatka> Notatki { get; } = new();

    public MainPage()
    {
        InitializeComponent();
        BindingContext = this;

        Notatki.Add(new Notatka("tenis", "Gra z Ewą w poniedziałek", true));
    }

    private void OnDodajClicked(object sender, EventArgs e)
    {
        string tytul = TytulEntry.Text ?? string.Empty;
        string tresc = TrescEntry.Text ?? string.Empty;

        Notatki.Add(new Notatka(tytul, tresc, wazna: false));

        TytulEntry.Text = string.Empty;
        TrescEntry.Text = string.Empty;
    }
}