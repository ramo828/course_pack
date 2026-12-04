import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("az", "tr", "en", "ru")
CUDA_GUIDE = "https://docs.nvidia.com/cuda/cuda-programming-guide/index.html"
GFG = "https://www.geeksforgeeks.org/cpp/cuda-tutorial/"


def loc(az, tr, en, ru):
    return dict(zip(LOCALES, (az, tr, en, ru)))


VECTOR_ADD = """#include <cuda_runtime.h>
#include <iostream>

__global__ void addOne(int* values, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) {
        values[i] += 1;
    }
}

int main() {
    int hostValues[4] = {2, 4, 6, 8};
    int* deviceValues = nullptr;

    if (cudaMalloc(reinterpret_cast<void**>(&deviceValues), sizeof(hostValues)) != cudaSuccess) {
        return 1;
    }
    if (cudaMemcpy(deviceValues, hostValues, sizeof(hostValues),
                   cudaMemcpyHostToDevice) != cudaSuccess) {
        cudaFree(deviceValues);
        return 1;
    }

    addOne<<<1, 4>>>(deviceValues, 4);
    const bool launchOk = cudaGetLastError() == cudaSuccess;
    const bool runOk = cudaDeviceSynchronize() == cudaSuccess;

    bool copyOk = false;
    if (launchOk && runOk) {
        copyOk = cudaMemcpy(hostValues, deviceValues, sizeof(hostValues),
                            cudaMemcpyDeviceToHost) == cudaSuccess;
    }
    cudaFree(deviceValues);
    if (!launchOk || !runOk || !copyOk) {
        std::cerr << "CUDA operation failed\\n";
        return 1;
    }
    for (int value : hostValues) {
        std::cout << value << ' ';
    }
    std::cout << '\\n';
}"""

BLOCK_REDUCTION = """__global__ void blockSums(const int* input, int* partial, int count) {
    __shared__ int tile[256];
    const int lane = threadIdx.x;
    const int index = blockIdx.x * blockDim.x + lane;
    tile[lane] = index < count ? input[index] : 0;
    __syncthreads();

    for (int stride = blockDim.x / 2; stride > 0; stride /= 2) {
        if (lane < stride) {
            tile[lane] += tile[lane + stride];
        }
        __syncthreads();
    }
    if (lane == 0) {
        partial[blockIdx.x] = tile[0];
    }
}"""

EVENT_TIMER = """cudaEvent_t start{};
cudaEvent_t stop{};
cudaEventCreate(&start);
cudaEventCreate(&stop);

// Warm up first; do not include allocation or host-device copies in this timing.
kernel<<<grid, block>>>(deviceInput, deviceOutput, count);
cudaDeviceSynchronize();
cudaEventRecord(start);
for (int repeat = 0; repeat < 100; ++repeat) {
    kernel<<<grid, block>>>(deviceInput, deviceOutput, count);
}
cudaEventRecord(stop);
cudaEventSynchronize(stop);

float milliseconds = 0.0F;
cudaEventElapsedTime(&milliseconds, start, stop);
std::cout << milliseconds / 100.0F << " ms per launch\\n";
cudaEventDestroy(start);
cudaEventDestroy(stop);"""

ATOMIC_HISTOGRAM = """__global__ void histogram(const int* input, unsigned int* bins, int count) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    if (index < count) {
        const int bin = input[index];
        if (0 <= bin && bin < 16) {
            atomicAdd(&bins[bin], 1U);
        }
    }
}"""

STREAMS = """cudaStream_t stream{};
cudaStreamCreate(&stream);
cudaMemcpyAsync(deviceInput, hostInput, bytes,
                cudaMemcpyHostToDevice, stream);
kernel<<<grid, block, 0, stream>>>(deviceInput, deviceOutput, count);
cudaMemcpyAsync(hostOutput, deviceOutput, bytes,
                cudaMemcpyDeviceToHost, stream);
cudaStreamSynchronize(stream);
cudaStreamDestroy(stream);"""

LESSONS = {
    "cuda_intro": {
        "title": loc("CUDA və GPU hesablamasına giriş", "CUDA ve GPU hesaplamaya giriş",
                     "Introduction to CUDA and GPU computing", "Введение в CUDA и вычисления на GPU"),
        "minutes": 28,
        "sections": [
            (loc("CUDA nədir?", "CUDA nedir?", "What is CUDA?", "Что такое CUDA?"),
             loc("CUDA NVIDIA-nın GPU-da ümumi təyinatlı paralel hesablamanı mümkün edən proqramlaşdırma platforması və modelidir. C++-a GPU kodu yazmaq üçün uzantılar, kitabxanalar və alətlər əlavə edir. Məqsəd hər proqramı GPU-ya köçürmək deyil: çoxlu müstəqil, eyni tipli işi olan məsələlər daha münasib namizəddir.",
                 "CUDA, NVIDIA GPU’larında genel amaçlı paralel hesaplamayı sağlayan bir programlama platformu ve modelidir. C++’a GPU kodu yazmak için uzantılar, kitaplıklar ve araçlar ekler. Amaç her programı GPU’ya taşımak değildir: çok sayıda bağımsız, benzer işi olan problemler daha uygundur.",
                 "CUDA is NVIDIA’s programming platform and model for general-purpose parallel work on its GPUs. It adds C++ language extensions, libraries, and tools for GPU code. The goal is not to move every program to a GPU: workloads with many independent, similar operations are the best candidates.",
                 "CUDA — платформа и модель NVIDIA для параллельных вычислений общего назначения на GPU. Она добавляет к C++ расширения, библиотеки и инструменты для GPU-кода. Не каждую программу стоит переносить на GPU: лучше всего подходят задачи с большим числом независимых однотипных операций.")),
            (loc("CPU, host, GPU və device", "CPU, host, GPU ve device", "CPU, host, GPU, and device", "CPU, host, GPU и device"),
             loc("Tətbiq adətən CPU-da başlayır. CUDA terminologiyasında CPU və onun yaddaşı host, GPU və onun yaddaşı device adlanır. Host işi hazırlayır və məlumatı ötürür; device isə kernel funksiyasını çoxlu thread-lərlə icra edir. Bu iki yaddaş sahəsi eyni deyil: lazım olan məlumatı köçürmək və nəticəni geri almaq planın bir hissəsidir.",
                 "Uygulama genellikle CPU’da başlar. CUDA terminolojisinde CPU ve belleği host, GPU ve belleği device olarak adlandırılır. Host işi hazırlar ve veriyi aktarır; device kernel işlevini çok sayıda thread ile yürütür. Bu iki bellek alanı aynı değildir: gereken veriyi aktarmak ve sonucu geri almak planın parçasıdır.",
                 "An application usually starts on the CPU. CUDA calls the CPU and its memory the host, and the GPU and its memory the device. The host prepares work and transfers data; the device runs a kernel using many threads. These are separate memory spaces, so transfers and returning results are part of the design.",
                 "Приложение обычно запускается на CPU. В терминологии CUDA CPU и его память называются host, а GPU и его память — device. Host подготавливает работу и передаёт данные; device выполняет ядро множеством потоков. Это разные области памяти, поэтому передачу данных и возврат результата нужно учитывать.")),
            (loc("İş yükünü seç", "İş yükünü seç", "Choose a suitable workload", "Выберите подходящую задачу"),
             loc("GPU sürəti thread sayına görə avtomatik alınmır. Kiçik tapşırıqda kernel-i başlatmaq və məlumat köçürmək hesablamanın özündən uzun çəkə bilər. Əvvəlcə CPU həllini düzgün qur, sonra ölçü götür; yalnız kifayət qədər paralel işi olan və nəticəsi yoxlanmış hissəni sürətləndirməyə çalış.",
                 "GPU hızı yalnız thread sayısından gelmez. Küçük işlerde kernel başlatmak ve veri aktarmak hesaplamanın kendisinden uzun sürebilir. Önce doğru bir CPU çözümü kurup ölç; sonra yeterince paralel işi olan ve sonucu doğrulanmış bölümü hızlandır.",
                 "A GPU is not automatically faster just because it has many threads. For a small task, launching a kernel and transferring data may take longer than the computation. Start with a correct CPU baseline, measure it, and accelerate only a sufficiently parallel part whose result you can verify.",
                 "Большое число потоков само по себе не гарантирует ускорения. Для небольшой задачи запуск ядра и передача данных могут занять больше времени, чем вычисления. Сначала получите корректное решение на CPU и измерьте его; ускоряйте только достаточно параллельную часть с проверяемым результатом.")),
            (loc("Quraşdırmanı yoxla", "Kurulumu denetle", "Check the installation", "Проверьте установку"),
             loc("CUDA Toolkit üçün uyğun NVIDIA GPU, uyğun sürücü və Toolkit lazımdır. Linux və Windows dəstəklənir; müasir CUDA Toolkit macOS-da dəstəklənmir. `nvidia-smi` GPU/sürücü məlumatını, `nvcc --version` isə CUDA kompilyatorunun quraşdırıldığını göstərir. Toolkit versiyasını GPU və sürücü dəstəyi ilə tutuşdur.",
                 "CUDA Toolkit için uyumlu NVIDIA GPU, sürücü ve Toolkit gerekir. Linux ve Windows desteklenir; güncel CUDA Toolkit macOS’ta desteklenmez. `nvidia-smi` GPU/sürücü bilgisini, `nvcc --version` CUDA derleyicisinin kurulu olduğunu gösterir. Toolkit sürümünü GPU ve sürücü desteğiyle karşılaştır.",
                 "The CUDA Toolkit requires a supported NVIDIA GPU, compatible driver, and Toolkit. Linux and Windows are supported; current CUDA Toolkit releases do not support macOS. `nvidia-smi` reports GPU/driver details and `nvcc --version` checks the CUDA compiler. Match Toolkit, GPU, and driver support.",
                 "Для CUDA Toolkit нужны совместимые GPU NVIDIA, драйвер и сам Toolkit. Поддерживаются Linux и Windows; современные версии CUDA Toolkit не поддерживают macOS. `nvidia-smi` показывает сведения о GPU и драйвере, а `nvcc --version` проверяет компилятор CUDA. Сверьте версии Toolkit, GPU и драйвера.")),
        ],
        "diagram": loc("CPU/host işi hazırlayıb məlumatı ötürür; GPU/device kernel-i paralel icra edir, sonra nəticə host-a qayıdır.",
                        "CPU/host işi hazırlar ve veriyi aktarır; GPU/device kernel’i paralel çalıştırır, sonuç host’a döner.",
                        "The CPU/host prepares and transfers data; the GPU/device runs the kernel in parallel, then returns results.",
                        "CPU/host подготавливает и передаёт данные; GPU/device параллельно выполняет ядро, затем возвращает результат."),
        "code": "nvidia-smi\nnvcc --version",
        "language": "bash",
        "code_title": loc("Alətləri yoxla", "Araçları doğrula", "Verify the tools", "Проверка инструментов"),
    },
    "cuda_basics": {
        "title": loc("CUDA kernel-i və ilk proqram", "CUDA kernel’i ve ilk program",
                     "CUDA kernels and a first program", "Ядро CUDA и первая программа"),
        "minutes": 40,
        "sections": [
            (loc("Kernel-i başa düş", "Kernel’i anla", "Understand a kernel", "Разберитесь с ядром"),
             loc("Kernel GPU-da işləyən funksiyadır. `__global__` host-dan başladılan kernel-i elan edir. Başlatma yazılışı `kernel<<<grid, block>>>(...)` grid-dəki blokların və hər blokdakı thread-lərin sayını verir. Başlatma asinxrondur: CPU çağırışı növbəyə qoyur, GPU işi daha sonra icra edir.",
                 "Kernel, GPU’da çalışan bir işlevdir. `__global__`, host’tan başlatılan kernel’i bildirir. `kernel<<<grid, block>>>(...)` sözdizimi grid’deki blok sayısını ve her bloktaki thread sayısını belirtir. Başlatma eşzamansızdır: CPU çağrıyı sıraya koyar, GPU işi sonra yürütür.",
                 "A kernel is a function that runs on the GPU. `__global__` declares a kernel launched by the host. The `kernel<<<grid, block>>>(...)` syntax specifies the number of blocks in the grid and threads per block. Launches are asynchronous: the CPU queues the call and the GPU executes it later.",
                 "Ядро — функция, выполняемая на GPU. `__global__` объявляет ядро, запускаемое с host. Синтаксис `kernel<<<grid, block>>>(...)` задаёт число блоков в сетке и потоков в блоке. Запуск асинхронный: CPU ставит вызов в очередь, GPU выполняет его позже.")),
            (loc("Hər thread-ə indeks ver", "Her thread’e indeks ver", "Give each thread an index", "Назначьте потокам индексы"),
             loc("Birölçülü nümunədə global indeks `blockIdx.x * blockDim.x + threadIdx.x` düsturudur. `threadIdx.x` blokdakı thread-i, `blockIdx.x` bloku, `blockDim.x` blok ölçüsünü göstərir. Grid və blok ölçülərini yuvarlaq seçəndə son blokda artıq thread-lər yaranır; buna görə kernel daxilində `i < count` sərhəd yoxlaması mütləqdir.",
                 "Tek boyutlu örnekte global indeks `blockIdx.x * blockDim.x + threadIdx.x` formülüdür. `threadIdx.x` blok içindeki thread’i, `blockIdx.x` bloğu, `blockDim.x` blok boyutunu gösterir. Grid ve blok boyutlarını yuvarlarken son blokta fazla thread oluşabilir; bu nedenle kernel içinde `i < count` sınır denetimi gerekir.",
                 "For a one-dimensional problem, the global index is `blockIdx.x * blockDim.x + threadIdx.x`. `threadIdx.x` identifies a thread within its block, `blockIdx.x` the block, and `blockDim.x` the block size. Rounded launch dimensions may create extra threads in the last block, so guard each access with `i < count`.",
                 "Для одномерной задачи глобальный индекс равен `blockIdx.x * blockDim.x + threadIdx.x`. `threadIdx.x` обозначает поток в блоке, `blockIdx.x` — блок, `blockDim.x` — размер блока. Округление размеров запуска может создать лишние потоки в последнем блоке, поэтому проверяйте `i < count`.")),
            (loc("Host və device yaddaşı arasında köçür", "Host ve device belleği arasında aktar", "Transfer between host and device", "Передача между host и device"),
             loc("`cudaMalloc` device yaddaşında yer ayırır. `cudaMemcpy` ölçü və istiqamət alır: `cudaMemcpyHostToDevice` host-dan device-ə, `cudaMemcpyDeviceToHost` isə əks istiqamətə köçürür. Kernel xətasını `cudaGetLastError` ilə, asinxron icra xətasını isə `cudaDeviceSynchronize` nəticəsi ilə yoxla. Sonda ayrılmış device yaddaşını `cudaFree` ilə burax.",
                 "`cudaMalloc` device belleğinde yer ayırır. `cudaMemcpy` boyut ve yön alır: `cudaMemcpyHostToDevice` host’tan device’a, `cudaMemcpyDeviceToHost` ters yönde kopyalar. Kernel başlatma hatasını `cudaGetLastError`, eşzamansız yürütme hatasını `cudaDeviceSynchronize` sonucu ile denetle. İş bitince device belleğini `cudaFree` ile bırak.",
                 "`cudaMalloc` allocates device memory. `cudaMemcpy` takes a size and direction: `cudaMemcpyHostToDevice` copies host-to-device, while `cudaMemcpyDeviceToHost` copies back. Check launch errors with `cudaGetLastError` and asynchronous execution errors with `cudaDeviceSynchronize`. Release device memory with `cudaFree`.",
                 "`cudaMalloc` выделяет память device. `cudaMemcpy` принимает размер и направление: `cudaMemcpyHostToDevice` копирует с host на device, а `cudaMemcpyDeviceToHost` — обратно. Ошибку запуска проверяйте через `cudaGetLastError`, ошибку асинхронного выполнения — по результату `cudaDeviceSynchronize`. Освобождайте память device вызовом `cudaFree`.")),
            (loc("Nümunəni işlət", "Örneği çalıştır", "Build and run", "Соберите и запустите"),
             loc("Faylı `.cu` kimi saxla və CUDA Compiler (`nvcc`) ilə qur. Kod dörd elementi artırır; gözlənilən çıxış `3 5 7 9`-dur. Real proqramda hər CUDA çağırışının statusunu yoxla və ayrılmış yaddaşı bütün uğursuzluq yollarında da təmizlə.",
                 "Dosyayı `.cu` olarak kaydet ve CUDA derleyicisi (`nvcc`) ile derle. Kod dört elemanı bir artırır; beklenen çıktı `3 5 7 9` olur. Gerçek uygulamada her CUDA çağrısının durumunu denetle ve ayrılan belleği hata yollarında da temizle.",
                 "Save the file as `.cu` and build it with the CUDA compiler (`nvcc`). The kernel increments four elements, so the expected output is `3 5 7 9`. In production code, check every CUDA status and release allocated memory on every failure path.",
                 "Сохраните файл с расширением `.cu` и соберите его компилятором CUDA (`nvcc`). Ядро увеличивает четыре элемента; ожидаемый вывод — `3 5 7 9`. В реальном приложении проверяйте статус каждого вызова CUDA и освобождайте память на всех путях ошибки.")),
        ],
        "diagram": loc("Host yaddaşından device yaddaşına köçürmə → kernel launch → sinxronizasiya və xəta yoxlaması → nəticəni geri köçürmə.",
                        "Host belleğinden device belleğine aktarım → kernel başlatma → eşzamanlama ve hata denetimi → sonucu geri aktarma.",
                        "Copy host to device → launch kernel → synchronize and check errors → copy result back.",
                        "Копирование host → device → запуск ядра → синхронизация и проверка ошибок → возврат результата."),
        "code": VECTOR_ADD,
        "language": "cuda",
        "code_title": loc("Tam vektor nümunəsi", "Tam vektör örneği", "Complete vector example", "Полный пример сложения векторов"),
        "build": "nvcc -std=c++17 -O2 vector_add.cu -o vector_add\n./vector_add",
    },
    "cuda_threads_memory": {
        "title": loc("Thread iyerarxiyası və yaddaş", "Thread hiyerarşisi ve bellek",
                     "Thread hierarchy and memory", "Иерархия потоков и память"),
        "minutes": 38,
        "sections": [
            (loc("Grid, blok və thread", "Grid, blok ve thread", "Grid, block, and thread", "Сетка, блок и поток"),
             loc("CUDA işi üç səviyyədə qruplaşdırır: grid bloklardan, blok isə thread-lərdən ibarətdir. `gridDim` grid ölçüsünü bildirir. 2D massivdə `row = blockIdx.y * blockDim.y + threadIdx.y` və `col = blockIdx.x * blockDim.x + threadIdx.x` hesablanır. Kernel-in grid və blok ölçüsü host-da launch zamanı verilir.",
                 "CUDA işi üç düzeyde gruplar: grid bloklardan, blok thread’lerden oluşur. `gridDim` grid boyutunu bildirir. 2B dizide `row = blockIdx.y * blockDim.y + threadIdx.y` ve `col = blockIdx.x * blockDim.x + threadIdx.x` hesaplanır. Grid ve blok boyutu host’tan başlatma sırasında verilir.",
                 "CUDA groups work into a grid of blocks, with threads inside each block. `gridDim` describes the grid dimensions. For a 2D array, compute `row = blockIdx.y * blockDim.y + threadIdx.y` and `col = blockIdx.x * blockDim.x + threadIdx.x`. The host supplies grid and block dimensions at launch.",
                 "CUDA группирует работу в сетку блоков, а потоки находятся внутри блока. `gridDim` описывает размеры сетки. Для двумерного массива вычисляют `row = blockIdx.y * blockDim.y + threadIdx.y` и `col = blockIdx.x * blockDim.x + threadIdx.x`. Размеры сетки и блока задаются host при запуске.")),
            (loc("Global və shared yaddaş", "Global ve shared bellek", "Global and shared memory", "Глобальная и разделяемая память"),
             loc("`cudaMalloc` ilə alınan global yaddaş kernel çağırışları arasında qalır və bütün grid üçün görünür. `__shared__` yaddaşı isə bir blokun thread-ləri arasında paylaşılır, daha sürətlidir, amma ölçüsü məhduddur. Blok thread-ləri shared yaddaşı birlikdə doldurub təkrar oxuya bilər; sərhəd yoxlaması yenə lazımdır.",
                 "`cudaMalloc` ile ayrılan global bellek kernel çağrıları arasında kalır ve tüm grid tarafından görülür. `__shared__` bellek yalnızca bir blokun thread’leri arasında paylaşılır; daha hızlıdır ama boyutu sınırlıdır. Blok thread’leri shared belleği birlikte doldurup tekrar kullanabilir; sınır denetimi yine gerekir.",
                 "Global memory allocated by `cudaMalloc` persists across kernel launches and is visible to the grid. `__shared__` memory is shared only by threads in one block; it is faster but limited in size. Threads can cooperatively load and reuse a tile, while still checking bounds.",
                 "Глобальная память, выделенная через `cudaMalloc`, доступна сетке и сохраняется между запусками ядра. Память `__shared__` разделяется только потоками одного блока; она быстрее, но ограничена по размеру. Потоки блока могут совместно загрузить и повторно использовать фрагмент, продолжая проверять границы.")),
            (loc("Blok daxilində sinxronizasiya", "Blok içinde eşzamanlama", "Synchronize within a block", "Синхронизация внутри блока"),
             loc("`__syncthreads()` həmin blokun bütün thread-lərini baryerdə gözlədir. Bütün thread-lər shared yaddaşa yazdıqdan sonra oxumaq üçün baryer qoy; dövrədə paylaşılmış məlumat hər addımda yenilənirsə, hər addımdan sonra da baryer lazımdır. Bu çağırış fərqli blokları sinxronlaşdırmır.",
                 "`__syncthreads()` aynı bloktaki tüm thread’leri bariyerde bekletir. Tüm thread’ler shared belleğe yazdıktan sonra okumadan önce bariyer koy; döngüde paylaşılan veri her adımda değişiyorsa her adımdan sonra da bariyer gerekir. Bu çağrı farklı blokları eşzamanlamaz.",
                 "`__syncthreads()` makes all threads in that block wait at a barrier. Place it before reading values that every thread has written to shared memory; if shared data changes each loop step, synchronize after each step. It does not synchronize different blocks.",
                 "`__syncthreads()` заставляет все потоки блока ждать на барьере. Используйте его перед чтением данных, которые все потоки записали в shared-память; если данные меняются на каждом шаге цикла, ставьте барьер после каждого шага. Вызов не синхронизирует разные блоки.")),
            (loc("Host/device funksiyalarının seçimi", "Host/device işlevlerini seçme", "Select host/device functions", "Выбор функций host/device"),
             loc("`__host__` funksiyanın CPU-da, `__device__` GPU-da çağırıla biləcəyini bildirir. Eyni sadə köməkçi funksiyanı hər iki tərəfdə işlətmək lazım olanda `__host__ __device__` birlikdə yazılır. Adi C++ funksiyası avtomatik olaraq GPU-da işlək olmur.",
                 "`__host__` işlevin CPU’da, `__device__` ise GPU’da çağrılabileceğini belirtir. Basit bir yardımcı işlevin iki tarafta da kullanılabilmesi için `__host__ __device__` birlikte yazılır. Normal C++ işlevi kendiliğinden GPU’da çalışmaz.",
                 "`__host__` marks a function callable on the CPU; `__device__` marks one callable on the GPU. Use both on a simple helper when it must run on either side. An ordinary C++ function is not automatically callable on the GPU.",
                 "`__host__` отмечает функцию, вызываемую на CPU, а `__device__` — на GPU. Оба атрибута используют вместе для простой функции, доступной с обеих сторон. Обычная функция C++ автоматически не становится доступной на GPU.")),
        ],
        "diagram": loc("Grid → bloklar → thread-lər; shared yaddaş yalnız bir blokun thread-ləri arasında ortaqdır.",
                        "Grid → bloklar → thread’ler; shared bellek yalnızca bir blokun thread’leri arasında ortaktır.",
                        "Grid → blocks → threads; shared memory is shared only within one block.",
                        "Сетка → блоки → потоки; shared-память общая только для потоков одного блока."),
        "code": BLOCK_REDUCTION,
        "language": "cuda",
        "code_title": loc("Bir blokda shared-memory cəmi", "Bir blokta shared-memory toplamı", "Block-local shared-memory reduction", "Суммирование в shared-памяти блока"),
    },
    "cuda_performance": {
        "title": loc("CUDA performansını ölçmək və yaxşılaşdırmaq",
                     "CUDA performansını ölçme ve iyileştirme",
                     "Measure and improve CUDA performance", "Измерение и повышение производительности CUDA"),
        "minutes": 35,
        "sections": [
            (loc("Əvvəl ölç, sonra optimallaşdır", "Önce ölç, sonra iyileştir", "Measure before optimizing", "Сначала измеряйте"),
             loc("Eyni giriş və eyni nəticə ilə CPU və GPU variantlarını müqayisə et. GPU vaxtına host-device köçürməsini də daxil edib-etmədiyini açıq yaz. Kiçik massivlərdə köçürmə və launch xərci qazancı silə bilər. Kernel-i bir dəfə işə salmaqla qərar vermə: isinmə, təkrarlar və sabit ölçmə apar.",
                 "Aynı girdi ve aynı sonuçla CPU ve GPU sürümlerini karşılaştır. GPU süresine host-device aktarımını dahil edip etmediğini açıkça belirt. Küçük dizilerde aktarım ve başlatma maliyeti kazancı silebilir. Tek çalıştırmayla karar verme; ısınma, tekrar ve kararlı ölçüm kullan.",
                 "Compare CPU and GPU versions using the same input and verified result. State whether timing includes host-device transfers. For small arrays, transfers and launch overhead can erase any gain. Do not judge from one run: warm up and measure repeated launches.",
                 "Сравнивайте версии CPU и GPU на одинаковых входных данных и проверяйте результат. Уточняйте, включает ли измерение передачу host-device. Для небольших массивов передачи и запуск могут свести выигрыш на нет. Не судите по одному запуску: прогрейте и измерьте несколько повторов.")),
            (loc("Yaddaş oxunuşunu uyğunlaşdır", "Bellek erişimini düzenle", "Improve memory access", "Улучшайте доступ к памяти"),
             loc("Warp adətən 32 thread-dən ibarət icra qrupudur. Eyni warp-dakı thread-lər ardıcıl global yaddaş ünvanlarını oxuyanda əməliyyat bir neçə daha səmərəli köçürməyə birləşə bilər; buna coalescing deyilir. Sətir-sütun indekslərini elə qur ki, yanaşı thread-lər yanaşı elementlərə müraciət etsin.",
                 "Warp genellikle 32 thread’den oluşan yürütme grubudur. Aynı warp içindeki thread’ler ardışık global bellek adreslerini okuduğunda işlemler daha verimli aktarımlarda birleştirilebilir; buna coalescing denir. Ardışık thread’lerin ardışık elemanlara erişeceği indeks düzeni kur.",
                 "A warp is usually a group of 32 threads scheduled together. When neighboring threads in a warp access neighboring global-memory addresses, accesses can be combined into more efficient transactions; this is coalescing. Arrange indices so adjacent threads touch adjacent elements.",
                 "Warp обычно представляет группу из 32 потоков, планируемых вместе. Если соседние потоки warp обращаются к соседним адресам global-памяти, обращения объединяются в более эффективные транзакции — это coalescing. Расположите индексы так, чтобы соседние потоки читали соседние элементы.")),
            (loc("Occupancy kompromisdir", "Occupancy bir ödünleşimdir", "Occupancy is a trade-off", "Occupancy — компромисс"),
             loc("Occupancy aktiv warp-ların multiprocessor üçün mümkün maksimuma nisbətidir. Daha yüksək occupancy həmişə daha sürətli kernel demək deyil. Registr istifadəsi, shared yaddaş, blok ölçüsü və hardware limitləri eyni anda resident ola bilən blok və warp sayını məhdudlaşdırır. Əvvəl profiler ilə bottleneck-i tap; yalnız ölçülmüş səbəbə görə dəyişiklik et.",
                 "Occupancy, etkin warp sayısının multiprocessor için mümkün en yüksek sayıya oranıdır. Yüksek occupancy her zaman daha hızlı kernel anlamına gelmez. Register kullanımı, shared bellek, blok boyutu ve donanım sınırları aynı anda çalışabilen blok ve warp sayısını kısıtlar. Önce profiler ile darboğazı bul; yalnızca ölçülen nedene göre değişiklik yap.",
                 "Occupancy is the ratio of active warps to the maximum supported on a multiprocessor. Higher occupancy does not always mean a faster kernel. Register use, shared memory, block size, and hardware limits constrain resident blocks and warps. Profile the bottleneck before changing launch settings.",
                 "Occupancy — отношение активных warp к максимально возможному числу на multiprocessor. Высокое occupancy не всегда означает более быстрое ядро. Регистры, shared-память, размер блока и ограничения оборудования ограничивают число одновременно размещённых блоков и warp. Сначала найдите узкое место профилировщиком.")),
            (loc("CUDA event ilə vaxt ölç", "CUDA event ile süreyi ölç", "Time work with CUDA events", "Измеряйте время событиями CUDA"),
             loc("CPU saatı ilə asinxron kernel launch vaxtını ölçsən, əsasən yalnız növbəyə qoyma vaxtını görərsən. CUDA event-ləri GPU zaman xəttində başlanğıc və son nöqtələri qeyd edir. Aşağıdakı nümunə isinmədən sonra 100 eyni kernel launch-ının orta vaxtını çıxarır; allocation və köçürmə ölçmədən kənardadır.",
                 "Eşzamansız kernel başlatmasını CPU saatiyle ölçersen çoğunlukla yalnızca sıraya koyma süresini görürsün. CUDA event’leri GPU zaman çizelgesinde başlangıç ve bitiş noktalarını kaydeder. Aşağıdaki örnek ısınmadan sonra 100 aynı kernel başlatmasının ortalama süresini ölçer; bellek ayırma ve aktarım ölçüm dışındadır.",
                 "Timing an asynchronous launch with a CPU clock often measures only enqueue time. CUDA events mark start and stop points on the GPU timeline. The example measures the average of 100 launches after warm-up; allocation and transfers are intentionally outside the timed interval.",
                 "Измерение асинхронного запуска часами CPU часто показывает только время постановки в очередь. События CUDA отмечают начало и конец на временной шкале GPU. Пример измеряет среднее для 100 запусков после прогрева; выделение памяти и передачи не входят в интервал.")),
        ],
        "diagram": loc("Сравнивай одинаковую работу; event измеряет GPU-время, а профиль показывает узкое место.",
                        "Aynı işi kıyasla; event GPU süresini ölçer, profiler darboğazı gösterir.",
                        "Compare equivalent work; events measure GPU time and a profiler reveals the bottleneck.",
                        "Сравнивайте одинаковую работу; event измеряет время GPU, profiler находит узкое место."),
        "code": EVENT_TIMER,
        "language": "cuda",
        "code_title": loc("CUDA event ilə GPU vaxtını ölç", "CUDA event ile GPU süresini ölç",
                          "Measure GPU time with CUDA events", "Измерение времени GPU событиями CUDA"),
    },
    "cuda_sync_libraries": {
        "title": loc("Sinxronizasiya, atomik əməliyyatlar və kitabxanalar",
                     "Eşzamanlama, atomik işlemler ve kitaplıklar",
                     "Synchronization, atomics, and libraries",
                     "Синхронизация, атомарные операции и библиотеки"),
        "minutes": 38,
        "sections": [
            (loc("Yarış şəraitini tanı", "Veri yarışını tanı", "Recognize a race", "Распознавайте гонку"),
             loc("Bir neçə thread eyni yaddaş ünvanını eyni vaxtda yeniləyirsə, nəticə icra sırasından asılı ola bilər. Bu, data race-dir. Histogramda çox thread eyni sayğacı artıra bildiyinə görə sadə `bins[bin]++` təhlükəsiz deyil; `atomicAdd` həmin yaddaş yeniləməsini atomik edir. Atomik əməliyyatlar toqquşanda ləngiyə bilər.",
                 "Birden çok thread aynı bellek adresini eşzamanlı güncelliyorsa sonuç yürütme sırasına bağlı olabilir; bu bir veri yarışıdır. Histogramda birçok thread aynı sayacı artırabileceğinden `bins[bin]++` güvenli değildir; `atomicAdd` güncellemeyi atomik yapar. Atomik işlemler çakışma olduğunda yavaşlayabilir.",
                 "If several threads update the same address at once, the result can depend on execution order: a data race. In a histogram, many threads may increment one bin, so plain `bins[bin]++` is unsafe. `atomicAdd` makes that update atomic, though contention can reduce performance.",
                 "Если несколько потоков одновременно обновляют один адрес, результат может зависеть от порядка выполнения — это гонка данных. В гистограмме многие потоки могут увеличить один счётчик, поэтому `bins[bin]++` небезопасно. `atomicAdd` выполняет атомарное обновление, но конкуренция может снизить скорость.")),
            (loc("Sinxronizasiyanın sərhədini anla", "Eşzamanlamanın sınırını anla", "Understand synchronization scope", "Понимайте область синхронизации"),
             loc("Əvvəlki dərsdəki `__syncthreads()` yalnız eyni blokun thread-lərini gözlədir. Bütün grid üçün hər yerdə istifadə edilə bilən ümumi baryer deyil. Bloklar arasında nəticə ötürmək üçün kernel mərhələlərini ayır, uyğun atomik əməliyyat seç və ya device-wide sinxronizasiya et; lazımsız qlobal gözləmələrdən qaç.",
                 "Önceki dersteki `__syncthreads()` yalnızca aynı blokun thread’lerini bekletir. Tüm grid için kullanılabilen genel bir bariyer değildir. Bloklar arasında sonuç aktarmak için kernel aşamalarını ayır, uygun atomik işlem seç veya device genelinde eşzamanla; gereksiz genel beklemelerden kaçın.",
                 "The `__syncthreads()` from the previous lesson waits only for threads in one block; it is not a grid-wide barrier. To exchange results across blocks, separate kernel phases, use an appropriate atomic operation, or synchronize the device. Avoid unnecessary global waits.",
                 "`__syncthreads()` из предыдущего урока ожидает только потоки одного блока; это не барьер для всей сетки. Для обмена между блоками разделяйте этапы ядрами, используйте подходящую атомарную операцию или синхронизируйте устройство. Избегайте лишних глобальных ожиданий.")),
            (loc("Stream ilə işi növbəyə qoy", "Stream ile işi sıraya koy", "Queue work with a stream", "Ставьте работу в очередь stream"),
             loc("CUDA stream-i ardıcıllığı qorunan əməliyyatlar növbəsidir. Eyni stream-də köçürmə, kernel və nəticə köçürməsi verilən sıra ilə gedir; host isə asinxron əməliyyat bitənə qədər başqa iş görə bilər. Host buffer-larının əməliyyat bitənədək dəyişdirilməməsi vacibdir. Stream-lər arasında real paralellik hardware və resurslardan asılıdır.",
                 "CUDA stream’i, sırası korunan işlemler kuyruğudur. Aynı stream içindeki aktarım, kernel ve sonuç aktarımı sırayla yürür; host, eşzamansız işlem sürerken başka iş yapabilir. İşlem bitene kadar host tamponlarının değiştirilmemesi gerekir. Stream’ler arası gerçek paralellik donanım ve kaynaklara bağlıdır.",
                 "A CUDA stream is an ordered queue of operations. Copies, kernels, and result copies in one stream execute in order, while the host can do other work during asynchronous operations. Do not modify host buffers before their transfer completes. Actual overlap between streams depends on hardware and resources.",
                 "CUDA stream — очередь операций с сохранением порядка. Копии, ядра и возврат результата в одном stream выполняются последовательно, пока host может делать другую работу. Не изменяйте host-буферы до завершения передачи. Реальное перекрытие stream зависит от оборудования и ресурсов.")),
            (loc("Əvvəl kitabxanaya bax", "Önce kitaplıklara bak", "Prefer established libraries", "Сначала используйте библиотеки"),
             loc("Matrix hasilı üçün cuBLAS, Fourier çevrilməsi üçün cuFFT, ümumi C++ parallel alqoritmləri üçün Thrust kimi kitabxanalar optimallaşdırılmış hazır əməliyyatlar verir. Xüsusi kernel yazmaqdan əvvəl giriş-çıxış formatını, dəqiqliyi və performansı ölç; hazır kitabxana həm daha etibarlı, həm də daha sürətli ola bilər.",
                 "Matris işlemleri için cuBLAS, Fourier dönüşümü için cuFFT, genel C++ paralel algoritmaları için Thrust gibi kitaplıklar optimize hazır işlemler sunar. Özel kernel yazmadan önce girdi-çıktı biçimini, doğruluğu ve performansı ölç; hazır kitaplık daha güvenilir ve hızlı olabilir.",
                 "Libraries such as cuBLAS for linear algebra, cuFFT for Fourier transforms, and Thrust for parallel C++ algorithms provide tuned operations. Before writing a custom kernel, check data formats, precision, and performance: a library can be both safer and faster.",
                 "Библиотеки cuBLAS для линейной алгебры, cuFFT для преобразования Фурье и Thrust для параллельных алгоритмов C++ предоставляют оптимизированные операции. Перед собственным ядром проверьте форматы данных, точность и скорость: готовая библиотека может быть надёжнее и быстрее.")),
        ],
        "diagram": loc("Atomik əməliyyat eyni sayğacın yenilənməsini qoruyur; stream köçürmə və kernel ardıcıllığını saxlayır.",
                        "Atomik işlem aynı sayacın güncellenmesini korur; stream aktarım ve kernel sırasını korur.",
                        "An atomic operation protects a shared counter; a stream preserves the order of copies and kernels.",
                        "Атомарная операция защищает общий счётчик; stream сохраняет порядок копий и ядер."),
        "code": ATOMIC_HISTOGRAM + "\n\n// A single stream can order transfers and a kernel.\n" + STREAMS,
        "language": "cuda",
        "code_title": loc("Təhlükəsiz histogram və stream", "Güvenli histogram ve stream",
                          "Safe histogram and stream", "Безопасная гистограмма и stream"),
    },
}


def span(text, bold=False, kind="text"):
    value = {"type": kind, "text": text}
    if bold:
        value["bold"] = True
    return value


def update():
    for stem, lesson in LESSONS.items():
        for language in LOCALES:
            path = ROOT / f"courses/cpp/{language}/topics/{stem}.json"
            topic = json.loads(path.read_text(encoding="utf-8"))
            spans = []
            for heading, body in lesson["sections"]:
                spans.extend([span(heading[language] + "\n", True), span(body[language] + "\n\n")])
            if stem in ("cuda_intro", "cuda_basics", "cuda_threads_memory", "cuda_performance"):
                caption = lesson["diagram"][language]
                diagram_id = {
                    "cuda_intro": "cpp_cuda_host_device_flow",
                    "cuda_basics": "cpp_cuda_launch_memory_flow",
                    "cuda_threads_memory": "cpp_cuda_thread_memory_hierarchy",
                    "cuda_performance": "cpp_cuda_performance_flow",
                }[stem]
                spans.append({"type": "diagram", "id": diagram_id, "caption": caption})
            else:
                spans.append({"type": "diagram", "id": "cpp_cuda_atomic_stream_flow",
                              "caption": lesson["diagram"][language]})
            spans.extend([span(lesson["code_title"][language] + "\n", True),
                          {"type": "code", "language": lesson["language"], "code": lesson["code"], "showCopyButton": True}])
            if lesson.get("build"):
                spans.extend([span(loc("Qur və işə sal", "Derle ve çalıştır", "Build and run", "Сборка и запуск")[language] + "\n", True),
                              {"type": "code", "language": "bash", "code": lesson["build"], "showCopyButton": True}])
            tip = {
                "az": "Öyrənmə nümunəsidir: praktik tətbiqdə hər CUDA çağırışının statusunu yoxla və bütün resursları səhv baş verəndə də təmizlə.",
                "tr": "Bu bir öğretim örneğidir: gerçek uygulamada her CUDA çağrısının durumunu denetle ve hata durumlarında da tüm kaynakları temizle.",
                "en": "This is a teaching example: check every CUDA call and release all resources on every error path in production code.",
                "ru": "Это учебный пример: в реальном приложении проверяйте каждый вызов CUDA и освобождайте ресурсы на всех путях ошибки.",
            }[language]
            spans.append(span(tip, kind="tip"))
            topic.update({
                "title": lesson["title"][language],
                "difficulty": "advanced",
                "sources": [GFG, CUDA_GUIDE],
                "estimatedMinutes": lesson["minutes"],
                "spans": spans,
            })
            path.write_text(json.dumps(topic, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Keep every catalog reference on the canonical, current NVIDIA guide URL.
    for path in [ROOT / "meta.json", *ROOT.glob("courses/cpp/*/index.json"),
                 *ROOT.glob("courses/cpp/*/topics/*.json")]:
        data = json.loads(path.read_text(encoding="utf-8"))

        def replace(value):
            if isinstance(value, dict):
                for key, child in list(value.items()):
                    if isinstance(child, str):
                        value[key] = child.replace("https://docs.nvidia.com/cuda/cuda-c-programming-guide/",
                                                    CUDA_GUIDE)
                    else:
                        replace(child)
            elif isinstance(value, list):
                for child in value:
                    replace(child)

        replace(data)
        if path.name == "meta.json":
            sources = set(data.get("sources", []))
            sources.discard("https://docs.nvidia.com/cuda/cuda-c-programming-guide/")
            sources.add(CUDA_GUIDE)
            data["sources"] = sorted(sources)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    update()
