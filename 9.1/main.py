import multiprocessing 
import math            
import time           

# Define a função matemática que queremos calcular a área
# Neste caso, f(x) = cosseno de x
def f(x):
    return math.cos(x)

# Calcula a área de um intervalo de forma adaptativa e recursiva
def adaptive_quad(func, left, right, f_left, f_right, area_lr, epsilon):
    # Calcula o ponto médio do intervalo.
    mid = (left + right) / 2.0
    f_mid = func(mid)
    
    # Calcula a área dividindo o intervalo em duas metades
    area_left_half = (f_left + f_mid) * (mid - left) / 2.0
    area_right_half = (f_mid + f_right) * (right - mid) / 2.0
    area_halves = area_left_half + area_right_half

    # Faz a comparação da area recebida com a área calculada
    # Se a diferença for menor que a tolerância (epsilon), o resultado é bom o suficiente
    if abs(area_lr - area_halves) <= epsilon:
        return area_halves

    # Se não for bom o suficiente, chama a função de novo para cada metade
    return (adaptive_quad(func, left, mid, f_left, f_mid, area_left_half, epsilon) +
            adaptive_quad(func, mid, right, f_mid, f_right, area_right_half, epsilon))

# Processo worker
def worker(task_queue, result_queue, func_to_integrate, epsilon):
    # O worker fica em um loop
    while True:
        # Pega uma tarefa da fila de tarefas. Se estiver vazia, ele espera
        task = task_queue.get()

        # Para se a tarefa for None, que é o sinal de término
        if task is None:
            break
        # Uma tarefa é um intervalo [esquerda, direita]
        left, right = task

        # Calcula a área para o  intervalo usando a função adaptativa
        f_left = func_to_integrate(left)
        f_right = func_to_integrate(right)
        initial_area = (f_left + f_right) * (right - left) / 2.0
        area = adaptive_quad(func_to_integrate, left, right, f_left, f_right, initial_area, epsilon)
        
        # Envia o resultado de volta para o gerente pela fila de resultados.
        result_queue.put(area)

# Classe Manager
class Manager:
    # Construtor com parametro e filas de tarefas e resultados
    def __init__(self, func, a, b, num_intervals, num_workers, epsilon):
        self.func = func
        self.a = a
        self.b = b
        self.num_intervals = num_intervals
        self.num_workers = num_workers
        self.epsilon = epsilon
        self.task_queue = multiprocessing.Queue()      # Fila para distribuir tarefas
        self.result_queue = multiprocessing.Queue()    # Fila para coletar resultados
        self.total_area = 0.0

    # Método que divide o problema em tarefas menores e as coloca na fila
    def _populate_tasks(self):
        # largura de cada intervalo
        width = (self.b - self.a) / self.num_intervals
        for i in range(self.num_intervals):
            task_left = self.a + i * width
            task_right = task_left + width
            self.task_queue.put((task_left, task_right))
        
        # Coloca um sinal de None para cada worker, para que eles saibam quando parar
        for _ in range(self.num_workers):
            self.task_queue.put(None)
    
    # Método que cria e inicia os workers
    def _start_workers(self):
        self.processes = []
        for _ in range(self.num_workers):
            p = multiprocessing.Process(
                target=worker, 
                args=(self.task_queue, self.result_queue, self.func, self.epsilon)
            )
            self.processes.append(p)
            p.start()
            
    # Método que coleta os resultados parciais da fila e os soma
    def _collect_results(self):
        for _ in range(self.num_intervals):
            area = self.result_queue.get()
            self.total_area += area
            
    # Espera todos os workers terminarem e junta os processos
    def _shutdown_workers(self):
        for p in self.processes:
            p.join()
    
    def run(self):
        print(f"Iniciando cálculo com {self.num_workers} workers para {self.num_intervals} tarefas.")
        start_time = time.time()

        # 1. Distribui as tarefas
        self._populate_tasks()
        # 2. Inicia os workers
        self._start_workers()
        # 3. Coleta os resultados
        self._collect_results()
        # 4. Espera todos terminarem
        self._shutdown_workers()
        
        end_time = time.time()
        print(f"Cálculo finalizado em {end_time - start_time:.4f} segundos.")
        
        return self.total_area

if __name__ == '__main__':
    # Definindo os parâmetros necessários
    INTEGRATION_PARAMS = {
        'func': f,                  
        'a': 0.0,                  
        'b': math.pi / 2,           # Intervalo de integração [0, π/2]
        'num_intervals': 50,       
        'num_workers': multiprocessing.cpu_count(), 
        'epsilon': 1e-9             
    }

    # Cria o objeto gerente e faz ele executar 
    manager = Manager(**INTEGRATION_PARAMS)

    final_area = manager.run()
    print("\n--- Resultado Final ---")
    print(f"Área total calculada: {final_area:.10f}")
    print(f"Valor exato esperado:  1.0000000000")