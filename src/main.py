import typer
from rich.console import Console
from rich.panel import Panel
from src.core.monitor import EcoMonitor

app = typer.Typer()
console = Console()


@app.command()
def measure(command: str = typer.Argument(..., help="O comando que você quer analisar. Ex: 'python script.py'")):
    """
    Mede a pegada de carbono da execução de um comando.
    """
    monitor = EcoMonitor()

    with console.status("[bold green]Monitorando consumo de energia...[/bold green]"):
        emissions, duration = monitor.run_command(command)

    # Conversões para tornar os dados "humanos"
    emissions_mg = emissions * 1_000_000 # Conversão de KG para MG

    # Criação do painel de resultados
    summary = f"""
        [bold]⏱️ Tempo de Execução:[/bold] {duration:.4f} s
        [bold]🌍 Emissões de CO2:[/bold] {emissions_mg:.4f} mg
        [bold]⚡ Consumo Energia:[/bold] {monitor.tracker.final_emissions_data.energy_consumed:.6f} kWh
        """
    console.print(Panel(summary, title="[bold green]Relatório Eco-Commit[/bold green]", expand=False))

    # Gamificação simples
    if emissions_mg < 0.1:
        console.print("\n[bold green]🌟 Excelente! Seu código é super verde![/bold green]")
    elif emissions_mg < 1.0:
        console.print("\n[bold yellow]⚠️ Atenção: Consumo moderado.[/bold yellow]")
    else:
        console.print("\n[bold red]🔥 Alto consumo! Considere otimizar loops ou I/O.[/bold red]")


if __name__ == "__main__":
    app()