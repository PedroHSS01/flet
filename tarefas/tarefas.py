import flet
from flet import (
    Checkbox,
    Column,
    FloatingActionButton,
    IconButton,
    OutlinedButton,
    Page,
    Row,
    Tab,
    Tabs,
    Text,
    TextField,
    Colors,
    Icons,
    Control
)
# classe de tarefas
class Task(Control):
    def __init__(self, task_name, task_status_change, task_delete):
        super().__init__()
        self.completed = False
        self.task_name = task_name
        self.task_status_change = task_status_change
        self.task_delete = task_delete

    def build(self):
        self.display_task = Checkbox(
            value= False, label=self.task_name, on_change=self.status_chaged
        )

        self.task_name = TextField(expand=1) # edção de tarefa

        self.display_view = Row(
            alignment='spaceBetween',
            
        )

#classe de aplicação
class TodoApp(Control):
    def build(self):
        self.new_task = TextField(
            hint_text= "Defina a tarefa",
            expand=True,
            on_submit=self.add_clicked,
        )
        self.tasks = Column()
        self.filter =Tabs(
            selected_index = 0,
            on_change =self.tab_changed,
            tab=[Tab(text='Todas as tarefas'), Tab(text='Tarefas a fazer '), Tab(text='Tarefas concluídas')]
        )

        return Column(
            width=600,
            controls=[
                Row([Text(value="Tarefas",
                          style="headlineMedium")], alignment='center'),
                Row(
                    controls=[
                        self.new_task,
                        FloatingActionButton(icon=Icons.ADD, on_click= self.add_clicked),
                    ],
                ),
                Column(
                    spacing=20,
                    controls=[
                        self.filter,
                        self.tasks,
                        Row(
                            alignment='spaceBeteen',
                            vertical_alignment='center',
                            controls=[
                                self.Items_left,
                                OutlinedButton(
                                    text='Limpar tarefas concluídas'.upper(),
                                    on_click=self.add_clicked,
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        )
    
    def add_clicked(self):
        pass

def main(page: Page):
    page.title = 'App de Tarefas'
    page.horizontal_alignment= 'center'
    page.scroll ='adaptive'
    page.update()
    
    # instacia de class principal 
    app = TodoApp()
    #aplicação
    page.add(app)


flet.app(target=main)