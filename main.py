import tkinter as tk
from kernel.core import HybridKernel
from filesystem.vfs import VirtualFileSystem
from ui.desktop import HybridDesktopEnvironment


def main():
    # 1. Inicializar Núcleo Híbrido x86_64 (HAL, Memoria Virtual, IPC y Planificador)
    kernel = HybridKernel()

    # 2. Montar Sistema de Archivos Virtual (VFS) sobre el almacenamiento SSD
    vfs = VirtualFileSystem(total_blocks=128, block_size_kb=4, kernel=kernel)

    # 3. Inicializar Servidor Gráfico y Entorno de Escritorio en Modo Usuario
    root = tk.Tk()
    desktop = HybridDesktopEnvironment(root, kernel, vfs)

    # Abrir automáticamente el Monitor de Kernel para inspección inmediata
    desktop.launch_app("monitor")

    root.mainloop()


if __name__ == "__main__":
    main()