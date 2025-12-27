import subprocess
import time
from codecarbon import EmissionsTracker
from rich.console import Console

console = Console()


class EcoMonitor:
    def __init__(self, project_name="Eco-Commit-Run"):
        # Inicializa o rastreador.
        # measure_power_secs define a frequência de medição (em segundos)
        self.tracker = EmissionsTracker(
            project_name=project_name,
            measure_power_secs=0.5,
            save_to_file=True,  # Salva um CSV com os dados (útil para histórico)
            output_dir="."  # Salva na pasta atual
        )

    def run_command(self, command: str):
        """
        Inicia o tracker, roda o comando do usuário e para o tracker.
        """
        console.print(f"[bold green]🌱 Iniciando monitoramento para:[/bold green] [italic]{command}[/italic]")

        self.tracker.start()
        start_time = time.time()

        try:
            # Executa o comando passado pelo usuário no terminal
            result = subprocess.run(command, shell=True, capture_output=True, text=True)

            # Mostra a saída do comando original (se houver)
            if result.stdout:
                console.print(f"[dim]Output do comando:[/dim]\n{result.stdout}")
            if result.stderr:
                console.print(f"[bold red]Erro no comando:[/bold red]\n{result.stderr}")

        except Exception as e:
            console.print(f"[bold red]Erro ao executar:[/bold red] {e}")
        finally:
            end_time = time.time()
            emissions = self.tracker.stop()  # Retorna as emissões em kg
            duration = end_time - start_time

            return emissions, duration