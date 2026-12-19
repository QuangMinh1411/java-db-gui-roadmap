# Tóm tắt Học thuật: Môi trường phát triển (Ch. 2), Định nghĩa Lớp & Khởi tạo Đối tượng (Ch. 4), Kế thừa (Ch. 5)

> **Lưu ý từ Giảng viên về tài liệu nguồn (Source Transparency Notice):**
> 1. **Về trích dẫn vị trí:** Bản trích xuất tài liệu nguồn (*Core Java, Volume I – 14th Edition, Java 25*) không có số trang vật lý. Do đó, mọi ý chính đều được dẫn chiếu chính xác theo **Số mục (Section)**, **Hình vẽ (Figure)** và **Đoạn mã (Listing)** nguyên bản.
> 2. **Về tính toàn vẹn của dữ liệu nguồn (Các phần bị lược bớt hoặc cắt ngang):**
>    * **Chương 2:** Các mục **2.1** (Cài đặt JDK) và **2.2** (Công cụ dòng lệnh `javac`/`java`) không xuất hiện đầy đủ trong bản trích xuất; **Mục 2.3** có hình ảnh *Figure 2.3* (hộp thoại New Project trong Eclipse) và *Figure 2.5* (chạy `Welcome.java` trong Eclipse), nhưng bước 3–5 trong hướng dẫn Eclipse bị khuyết.
>    * **Chương 4:** Một số đoạn trong **Mục 4.3** (chi tiết về phương thức `raiseSalary`, `Objects.requireNonNull`, các phần giải thích về `private`/`public` và `static`) và **Mục 4.6** (bảng tổng hợp thứ tự khởi tạo khối `static`/instance block đầy đủ) bị cắt lề hoặc lược bớt; *Listing 4.6* (`ConstructorDemo.java`) bị cắt ngang sau dòng 48.
>    * **Chương 5:** Các mục con **5.1.1 – 5.1.7** (cú pháp đầy đủ của `Manager`, `Listing 5.1`, giải thích chi tiết bảng phương thức ảo - method table) bị lược bớt một phần nội dung giữa các đoạn.
> 3. **Nguyên tắc phân tách:** Nội dung rút trực tiếp từ tài liệu nguồn được gắn nhãn **`[Giáo trình]`**. Mọi phần bù đắp kỹ thuật, ví dụ hoàn chỉnh, bài tập thực hành và mini project do giảng viên biên soạn đều được gắn nhãn **`[Kiến thức bổ sung]`**.

---

## 1. Mục tiêu học tập (Learning Objectives) và Kiến thức tiên quyết (Prerequisites)

### 1.1. Kiến thức tiên quyết (Prerequisites)
* **`[Giáo trình - Ch. 1, Ch. 3]`**: Nắm vững các cấu trúc lập trình cơ bản trong Java (kiểu dữ liệu nguyên thủy, biến, toán tử, chuỗi `String`, mảng và cấu trúc điều khiển luồng).
* **`[Kiến thức bổ sung]`**: Biết thao tác cơ bản với hệ điều hành (quản lý tệp tin, mở cửa sổ dòng lệnh Terminal/Command Prompt) và có tư duy giải quyết vấn đề theo hướng thủ tục trước khi chuyển sang tư duy hướng đối tượng (Object-Oriented Programming - OOP).

### 1.2. Mục tiêu học tập (Learning Objectives)
Sau khi hoàn thành các mục học này, sinh viên có khả năng:
1. **`[Giáo trình - Mục 2.1–2.3]`**: Cài đặt JDK, sử dụng công cụ dòng lệnh (`javac`, `java`) và thiết lập môi trường phát triển tích hợp (Integrated Development Environment - IDE) như Eclipse để tạo dự án, biên dịch và thực thi chương trình Java.
2. **`[Giáo trình - Mục 4.3]`**: Thiết kế và định nghĩa các lớp (classes) tùy chỉnh với trường dữ liệu thể hiện (instance fields), phương thức khởi tạo (constructors), phương thức hành vi (methods), áp dụng tính đóng gói (encapsulation) và phân biệt rõ thành viên đối tượng với thành viên tĩnh (`static`).
3. **`[Giáo trình - Mục 4.6]`**: Vận dụng các cơ chế khởi tạo đối tượng nâng cao: nạp chồng constructor (overloading), giá trị khởi tạo mặc định (default initialization), constructor không tham số (no-argument constructor), gọi chéo constructor bằng `this(...)` và khối khởi tạo (initialization blocks).
4. **`[Giáo trình - Mục 5.1]`**: Xây dựng quan hệ kế thừa (inheritance) giữa lớp cha (superclass) và lớp con (subclass) bằng từ khóa `extends`, ghi đè phương thức (overriding), gọi constructor lớp cha bằng `super(...)`, hiểu cơ chế liên kết động (dynamic binding), từ khóa `final` và 4 mức kiểm soát truy cập (access control modifiers).

---

## 2. Các khái niệm quan trọng và Định nghĩa chính xác

| Khái niệm (Concept) | Định nghĩa chính xác & Nguồn trích dẫn |
| :--- | :--- |
| **Môi trường phát triển tích hợp (IDE)** | **`[Giáo trình - Mục 2.3]`**: Công cụ phần mềm mạnh mẽ và tiện lợi dùng cho công việc lập trình hằng ngày (như Eclipse, IntelliJ IDEA, NetBeans, Visual Studio Code), giúp tích hợp trình soạn thảo, trình biên dịch, công cụ chạy và bảng điều khiển console. |
| **Lớp (Class) & Đối tượng (Object)** | **`[Giáo trình - Mục 4.1, 4.1.2]`**: Một chương trình hướng đối tượng gồm các đối tượng có chức năng xác định và cách cài đặt ẩn (hidden implementation). Mỗi đối tượng có 3 đặc tính cốt lõi: **hành vi (behavior)**, **trạng thái (state)** và **định danh (identity)**. |
| **Biến đối tượng (Object variable)** | **`[Giáo trình - Mục 4.2.1]`**: Không trực tiếp *chứa* một đối tượng mà chỉ lưu trữ một **tham chiếu (reference)** trỏ tới đối tượng nằm ở vùng nhớ khác. Có thể gán bằng `null` để biểu thị việc không trỏ tới đối tượng nào. |
| **Trường dữ liệu thể hiện (Instance field)** | **`[Giáo trình - Mục 4.3.1, 4.6.2]`**: Các biến khai báo bên trong lớp (nhưng ngoài phương thức) lưu trữ trạng thái riêng của từng đối tượng. Nên được khai báo `private` để bảo vệ tính đóng gói. |
| **Trường dữ liệu tĩnh (Static field)** | **`[Giáo trình - Mục 4.3.7]`**: Biến được khai báo với từ khóa `static`, thuộc về **bản thân lớp** chứ không thuộc về bất kỳ đối tượng riêng lẻ nào (ví dụ: `private static int nextId;`). Tất cả các đối tượng của lớp dùng chung một bản sao duy nhất của trường `static`. |
| **Phương thức khởi tạo (Constructor)** | **`[Giáo trình - Mục 4.2.1, 4.3.2]`**: Là một phương thức đặc biệt có tên trùng với tên lớp, không có kiểu trả về, chỉ được gọi kết hợp với toán tử `new` nhằm tạo và khởi tạo trạng thái ban đầu cho đối tượng. |
| **Nạp chồng (Overloading)** | **`[Giáo trình - Mục 4.6.1]`**: Cơ chế cho phép một lớp có nhiều constructor (hoặc phương thức) cùng tên nhưng khác nhau về số lượng hoặc kiểu tham số. |
| **Tham số ngầm định (`this`)** | **`[Giáo trình - Mục 4.6.3, 4.6.6]`**: Từ khóa `this` có hai ý nghĩa: (1) đại diện cho đối tượng hiện tại đang được khởi tạo hoặc gọi phương thức (`this.salary = salary`); (2) dùng để gọi một constructor khác trong cùng lớp (`this("Employee #" + nextId, s)`). |
| **Kế thừa (Inheritance)** | **`[Giáo trình - Mục 4.1, 5.1]`**: Kỹ thuật xây dựng lớp mới (**subclass**) dựa trên lớp đã có (**superclass**). Lớp con tái sử dụng các phương thức của lớp cha và bổ sung thêm trường dữ liệu, phương thức chuyên biệt mới. |
| **Ghi đè phương thức (Overriding)** | **`[Giáo trình - Mục 5.1.2]`**: Việc lớp con cung cấp định nghĩa mới cho một phương thức đã có trong lớp cha để phù hợp với hành vi chuyên biệt hơn (nên gắn chú thích `@Override` để trình biên dịch kiểm tra). |
| **Kiểu trả về hiệp biến (Covariant return type)** | **`[Giáo trình - Mục 5.1]`**: Khi ghi đè phương thức, lớp con được phép thay đổi kiểu trả về thành một **lớp con** của kiểu trả về ở lớp cha (ví dụ: `Employee.getBuddy()` trả về `Employee`, còn `Manager.getBuddy()` có thể trả về `Manager`). |
| **Liên kết tĩnh (Static binding) & Liên kết động (Dynamic binding)** | **`[Giáo trình - Mục 5.1]`**: Nếu phương thức là `private`, `static`, `final` hoặc constructor, trình biên dịch biết chính xác phương thức nào sẽ được gọi (**static binding**). Ngược lại, phương thức được chọn dựa trên kiểu *thực tế* của đối tượng tại thời điểm chạy (**dynamic binding**). |
| **Lớp / Phương thức `final`** | **`[Giáo trình - Mục 5.1]`**: Lớp có từ khóa `final` không thể bị kế thừa (ví dụ: `public final class Executive extends Manager`). Phương thức `final` không thể bị lớp con ghi đè. |

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Quy trình biên dịch và thực thi chương trình với JDK & IDE (`[Giáo trình - Mục 2.2, 2.3]` & `[Kiến thức bổ sung]`)
1. **Cách thủ công qua dòng lệnh (`[Giáo trình - Ch. 2 / trích dẫn tại Ch. 3]`):**
   * Bước 1: Dùng trình biên dịch `javac FirstSample.java` để dịch mã nguồn sang mã máy ảo (bytecode) lưu trong tệp `FirstSample.class`.
   * Bước 2: Dùng trình khởi chạy `java FirstSample` (không ghi đuôi `.class`) để máy ảo Java (JVM) nạp tệp bytecode và thực thi phương thức `main`.
2. **Cách tự động qua IDE Eclipse (`[Giáo trình - Mục 2.3, Figure 2.3 & Figure 2.5]`):**
   * Bước 1: Tải và cài đặt gói *Eclipse IDE for Java Developers*.
   * Bước 2: Chọn **File → New → Project → Java Project** (*Figure 2.3*).
   * Bước 3: Mở tệp mã nguồn (ví dụ `Welcome.java`) trong khung soạn thảo.
   * Bước 4: Nhấp chuột phải vào tệp ở khung *Package Explorer*, chọn **Run → Run As → Java Application**. IDE tự động gọi `javac` và `java`, hiển thị kết quả trực tiếp tại khung *Console* (*Figure 2.5*).

### 3.2. Nguyên lý hoạt động của tham chiếu đối tượng & toán tử `new` (`[Giáo trình - Mục 4.2.1, Figure 4.3]`)
Xét câu lệnh `Date startTime = new Date();`:
1. Biểu thức `new Date()` cấp phát vùng nhớ cho một đối tượng kiểu `Date` trên Heap và gọi constructor để khởi tạo trạng thái.
2. Giá trị trả về của toán tử `new` là một **tham chiếu (reference)** (địa chỉ trỏ tới đối tượng vừa tạo).
3. Tham chiếu này được gán vào biến đối tượng `startTime`. Biến `startTime` chỉ giữ sợi dây liên kết tới đối tượng chứ không chứa bản thân dữ liệu của `Date`.

### 3.3. Thứ tự thực thi khi khởi tạo một đối tượng (`[Giáo trình - Mục 4.6.2, 4.6.6, Listing 4.6]` & `[Kiến thức bổ sung]`)
Khi câu lệnh `new Employee(...)` được gọi lần đầu tiên:
1. **Khởi tạo tĩnh (chỉ chạy 1 lần khi nạp lớp):** Các trường `static` và khối khởi tạo `static { ... }` (như trong *Listing 4.6* dùng `generator.nextInt(10000)` để gán `nextId`) được thực thi theo thứ tự xuất hiện trong mã nguồn.
2. **Khởi tạo mặc định:** Tất cả trường thể hiện (`instance fields`) được JVM tự động gán giá trị mặc định (`0` cho số, `false` cho `boolean`, `null` cho tham chiếu đối tượng).
3. **Khởi tạo tường minh và khối khởi tạo đối tượng:** Thực hiện các phép gán trực tiếp ở nơi khai báo trường (như `private String name = "";`) và các khối `{ ... }` (như `id = nextId; nextId++;`) theo đúng thứ tự viết trong lớp.
4. **Thực thi Constructor:** Nếu constructor gọi chéo `this(...)` hoặc `super(...)`, constructor được gọi sẽ chạy trước; sau đó phần thân còn lại của constructor hiện tại mới thực thi. *(Lưu ý Java 25 `[Giáo trình - Mục 4.6.6, 5.1.2]`: Từ Java 25, bạn có thể đặt các câu lệnh kiểm tra/chuẩn bị trong ngữ cảnh thực thi sớm - early execution context - trước khi gọi `this(...)` hoặc `super(...)`).*

### 3.4. Nguyên lý gọi constructor lớp cha và đa hình (`[Giáo trình - Mục 5.1.2]`)
1. Khi tạo một đối tượng lớp con (ví dụ `Manager`), constructor của `Manager` **không thể truy cập trực tiếp** các trường `private` của lớp cha `Employee`.
2. Do đó, constructor lớp con sử dụng cú pháp `super(name, salary, year, month, day);` để ủy quyền cho constructor lớp cha khởi tạo các trường dữ liệu chung.
3. Khi gọi một phương thức không phải `private`/`static`/`final` trên biến kiểu lớp cha (ví dụ `e.getSalary()`), JVM sẽ tra cứu **bảng phương thức (method table)** của kiểu *thực tế* mà `e` đang trỏ tới tại thời điểm chạy để quyết định gọi `Employee.getSalary()` hay `Manager.getSalary()`.

---

## 4. Thuật toán, Kiến trúc, Bảng và Sơ đồ quan trọng

### 4.1. Bảng tổng hợp 4 mức kiểm soát truy cập trong Java (`[Giáo trình - Mục 5.1]`)

| Mức truy cập (Modifier) | Trong cùng lớp | Trong cùng gói (`package`) | Lớp con ở gói khác (`subclass`) | Toàn bộ thế giới (Mọi lớp khác) |
| :--- | :---: | :---: | :---: | :---: |
| `private` | Có | Không | Không | Không |
| *(default / package-private)* | Có | Có | Không | Không |
| `protected` | Có | Có | Có | Không |
| `public` | Có | Có | Có | Có |

> *Nhận xét từ giáo trình `[Mục 5.1]`*: Quyền truy cập mặc định (không ghi modifier) cho phép mọi lớp trong cùng package truy cập — sách nhận xét đây là một thiết kế mặc định không mong muốn (*unfortunate default*).

### 4.2. Sơ đồ minh họa (Mermaid Diagrams)

#### Sơ đồ 1: Tham chiếu biến đối tượng (`[Giáo trình - Figure 4.3, Mục 4.2.1]`)
```mermaid
flowchart LR
    Var["Biến đối tượng:<br/>rightNow"] -->|"lưu tham chiếu<br/>(reference)"| Obj["Đối tượng Date trên Heap<br/>(Dữ liệu thời điểm hiện tại)"]
    NullVar["Biến đối tượng:<br/>startTime = null"] -.->|"không trỏ tới<br/>đối tượng nào"| Nothing(("null"))
```

#### Sơ đồ 2: Hệ thống phân cấp kế thừa Employee (`[Giáo trình - Figure 5.1, Mục 5.1.2]`)
```mermaid
classDiagram
    direction BT
    class Employee {
        -String name
        -double salary
        -LocalDate hireDay
        +getName() String
        +getSalary() double
        +raiseSalary(double byPercent)
    }
    class Manager {
        -double bonus
        +setBonus(double b)
        +getSalary() double
    }
    class Secretary
    class Programmer
    class Executive {
        <<final>>
    }

    Manager --|> Employee : extends
    Secretary --|> Employee : extends
    Programmer --|> Employee : extends
    Executive --|> Manager : extends
```

#### Sơ đồ 3: Chu trình khởi tạo đối tượng trong Java (`[Giáo trình - Mục 4.6.2, 4.6.6, 5.1.2]`)
```mermaid
flowchart TD
    Start["new SubClass(...)"] --> Static{"Lớp đã được<br/>nạp chưa?"}
    Static -- Chưa --> RunStatic["1. Chạy trường static &<br/>khối static { ... } (theo thứ tự)"]
    Static -- Rồi --> DefaultInit
    RunStatic --> DefaultInit["2. Gán giá trị mặc định cho instance fields<br/>(0, false, null)"]
    DefaultInit --> SuperCall["3. Gọi constructor lớp cha<br/>(super(...))"]
    SuperCall --> InstInit["4. Chạy gán trực tiếp &<br/>khối khởi tạo đối tượng { ... }"]
    InstInit --> Body["5. Thực thi phần thân còn lại<br/>của constructor"]
    Body --> Done([Trả về tham chiếu đối tượng])
```

#### Sơ đồ 4: Quy trình biên dịch và chạy trong IDE vs Dòng lệnh (`[Giáo trình - Mục 2.2, 2.3]`)
```mermaid
flowchart LR
    Src["Mã nguồn<br/>Welcome.java"] -->|"javac (hoặc Eclipse Build)"| Bytecode["Mã Bytecode<br/>Welcome.class"]
    Bytecode -->|"java Welcome (hoặc Run As Java App)"| JVM["Máy ảo Java (JVM)"]
    JVM --> Output["Kết quả trên<br/>Console"]
```

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### Ví dụ 1: Chương trình mẫu `Welcome.java` trong Eclipse (`[Giáo trình - Figure 2.5, Mục 2.3]`)
```java
/**
 * This program displays a greeting for the reader.
 */
void main() {
    String greeting = "Welcome to Core Java!";
    IO.println(greeting);
    IO.println("=".repeat(greeting.length()));
}
```
* **Giải thích từng phần:**
  * `/** ... */`: Chú thích tài liệu (Javadoc) mô tả chức năng chương trình.
  * `void main()`: Cú pháp rút gọn của phương thức khởi chạy trong Java hiện đại (Java 25).
  * `"=".repeat(greeting.length())`: Lặp lại ký tự `=` đúng bằng độ dài chuỗi `greeting` (21 ký tự).
* **Kết quả mong đợi (xác nhận trực tiếp từ Console trong *Figure 2.5*):**
  ```text
  Welcome to Core Java!
  =====================
  ```

### Ví dụ 2: Quá trình khởi tạo đối tượng với `static` block, `object` block và overloaded constructors (`[Giáo trình - Listing 4.6, Mục 4.6.6]`)
> *Lưu ý: Phần thân của `Employee()` và các getter bị cắt sau dòng 48 trong bản trích xuất giáo trình; giảng viên chỉ bổ sung phần đóng lớp và getter tối thiểu để mã có thể biên dịch được.*

```java
import java.util.random.RandomGenerator;

void main() {
    var staff = new Employee[3];

    staff[0] = new Employee("Harry", 40000);
    staff[1] = new Employee(60000);
    staff[2] = new Employee();

    for (Employee e : staff) {
        IO.println("name=" + e.getName() + ",id=" + e.getId()
                + ",salary=" + e.getSalary());
    }
}

class Employee {
    private static int nextId;

    private int id;
    private String name = ""; // instance field initialization
    private double salary;

    private static RandomGenerator generator = RandomGenerator.getDefault();

    // static initialization block (chạy 1 lần duy nhất)
    static {
        nextId = generator.nextInt(10000);
    }

    // object initialization block (chạy trước mỗi constructor)
    {
        id = nextId;
        nextId++;
    }

    // three overloaded constructors
    public Employee(String n, double s) {
        name = n;
        salary = s;
    }

    public Employee(double s) {
        // calls Employee(String, double)
        this("Employee #" + nextId, s);
    }

    public Employee() {
        // name initialized to "", salary not explicitly set (0.0)
    }

    // [Kiến thức bổ sung - Bổ sung getter để chương trình chạy hoàn chỉnh]
    public String getName() { return name; }
    public int getId() { return id; }
    public double getSalary() { return salary; }
}
```
* **Giải thích từng phần:**
  * `static { nextId = generator.nextInt(10000); }`: Khối khởi tạo tĩnh gán một số ngẫu nhiên từ $0$ đến $9999$ cho `nextId` ngay khi lớp `Employee` được nạp vào JVM.
  * `{ id = nextId; nextId++; }`: Khối khởi tạo đối tượng tự động cấp phát mã `id` duy nhất và tăng `nextId` lên 1 mỗi khi có một đối tượng `Employee` mới được tạo.
  * `this("Employee #" + nextId, s);`: Constructor 1 tham số tái sử dụng constructor 2 tham số nhằm tránh lặp mã nguồn.
* **Kết quả mong đợi (số `id` sẽ thay đổi ngẫu nhiên theo từng lần chạy):**
  ```text
  name=Harry,id=1421,salary=40000.0
  name=Employee #1422,id=1422,salary=60000.0
  name=,id=1423,salary=0.0
  ```

### Ví dụ 3: Kế thừa `Employee` → `Manager`, `super(...)` và ghi đè `getSalary()` (`[Kiến thức bổ sung - Dựa trên thiết kế Mục 5.1.2]`)
```java
import java.time.LocalDate;

void main() {
    var boss = new Manager("Carl Cracker", 80000, 1987, 12, 15);
    boss.setBonus(5000);

    var staff = new Employee[2];
    staff[0] = boss; // Đa hình: biến Employee trỏ tới đối tượng Manager
    staff[1] = new Employee("Harry Hacker", 50000, 1989, 10, 1);

    for (Employee e : staff) {
        IO.println("name=" + e.getName() + ", salary=" + e.getSalary());
    }
}

class Employee {
    private String name;
    private double salary;
    private LocalDate hireDay;

    public Employee(String name, double salary, int year, int month, int day) {
        this.name = name;
        this.salary = salary;
        this.hireDay = LocalDate.of(year, month, day);
    }

    public String getName() { return name; }
    public double getSalary() { return salary; }
    public LocalDate getHireDay() { return hireDay; }
}

class Manager extends Employee {
    private double bonus;

    public Manager(String name, double salary, int year, int month, int day) {
        super(name, salary, year, month, day); // Gọi constructor lớp cha
        this.bonus = 0;
    }

    public void setBonus(double b) { this.bonus = b; }

    @Override
    public double getSalary() {
        return super.getSalary() + bonus; // Tái sử dụng phương thức lớp cha
    }
}
```
* **Giải thích từng phần:**
  * `super(name, salary, year, month, day);`: Ủy quyền khởi tạo 3 trường `private` của lớp cha.
  * `@Override public double getSalary()`: Ghi đè phương thức tính lương; bắt buộc dùng `super.getSalary()` thay vì gọi `getSalary()` (nếu không sẽ gây đệ quy vô tận `StackOverflowError`).
  * Vòng lặp `for (Employee e : staff)` minh họa **liên kết động (dynamic binding)**: khi `e` trỏ tới `boss`, Java tự động gọi `Manager.getSalary()`.
* **Kết quả mong đợi:**
  ```text
  name=Carl Cracker, salary=85000.0
  name=Harry Hacker, salary=50000.0
  ```

---

## 6. Các lỗi phổ biến và Cách tránh (Common Pitfalls & Best Practices)

1. **Khai báo nhầm biến cục bộ che khuất trường thể hiện (Shadowing) (`[Giáo trình - Mục 4.3.2]`):**
   * *Lỗi:* Bên trong constructor hoặc phương thức, vô tình gõ lại kiểu dữ liệu (`double salary = s;`) thay vì `salary = s;`. Biến cục bộ `salary` sẽ che khuất trường `private double salary;`, khiến trường dữ liệu thực tế không bao giờ được cập nhật.
   * *Cách tránh:* Không gõ lại kiểu dữ liệu khi gán giá trị cho trường, hoặc dùng `this.salary = salary;`.
2. **Khai báo nhầm trường `instance` thành `static` (`[Giáo trình - Caution, Mục 4.3.7]`):**
   * *Lỗi:* Khai báo nhầm `private static String name;` cho lớp `Employee`. Trình biên dịch sẽ **không** báo lỗi, nhưng tất cả nhân viên sẽ bị ghi đè cùng một tên duy nhất!
   * *Cách tránh:* Chỉ dùng `static` cho dữ liệu thật sự dùng chung cho toàn bộ lớp (như biến đếm `nextId` hoặc hằng số).
3. **Kỳ vọng constructor không tham số luôn tồn tại (`[Giáo trình - Caution, Mục 4.6.3]`):**
   * *Lỗi:* Viết `Employee(String n, double s)` rồi sau đó gọi `new Employee()`. Java chỉ tự động tạo free no-argument constructor khi lớp **không có bất kỳ constructor nào khác**.
   * *Cách tránh:* Nếu muốn hỗ trợ `new ClassName()`, phải tự viết thêm `public ClassName() {}` khi đã có constructor có tham số.
4. **Gọi phương thức có thể ghi đè bên trong Constructor (`[Giáo trình - Caution, Mục 5.1]`):**
   * *Lỗi:* Constructor của lớp cha `Employee` gọi phương thức `description()`. Khi tạo đối tượng lớp con `Executive`, do đa hình, `Executive.description()` chạy trước khi các trường của `Executive` kịp khởi tạo, dẫn tới lỗi `NullPointerException`.
   * *Cách tránh:* Chỉ gọi các phương thức `private`, `static` hoặc `final` bên trong constructor.
5. **Quên dùng `super.method()` khi ghi đè phương thức (`[Kiến thức bổ sung - dựa trên Mục 5.1.2]`):**
   * *Lỗi:* Trong `Manager.getSalary()` viết `return getSalary() + bonus;` → gây lặp vô tận và sập chương trình (`StackOverflowError`).
   * *Cách tránh:* Luôn thêm tiền tố `super.` khi muốn gọi phiên bản phương thức ở lớp cha.
6. **Lạm dụng kế thừa cho quan hệ không phải “is–a” (`[Giáo trình - Mục 5.4 / cuối Ch. 5]`):**
   * *Lỗi:* Cho `Holiday extends GregorianCalendar`. Phương thức `add()` kế thừa từ lịch có thể cộng thêm 12 ngày và biến một ngày lễ thành ngày thường!
   * *Cách tránh:* Chỉ dùng kế thừa khi thỏa mãn chặt chẽ quan hệ **"is–a"** (ví dụ: `Manager` *là một* `Employee`) và mọi phương thức kế thừa đều có ý nghĩa với lớp con.

---

## 7. So sánh các công nghệ và phương pháp liên quan

### 7.1. Dòng lệnh (`javac`/`java`) vs IDE (Eclipse, IntelliJ IDEA, VS Code) (`[Giáo trình - Mục 2.2, 2.3]` & `[Kiến thức bổ sung]`)
| Tiêu chí | Công cụ dòng lệnh (`javac` / `java`) | IDE (Eclipse / IntelliJ IDEA / VS Code) |
| :--- | :--- | :--- |
| **Tốc độ & Tài nguyên** | Rất nhẹ, chạy trực tiếp trên Terminal. | Nặng hơn, cần nhiều RAM để lập chỉ mục mã nguồn. |
| **Hiệu năng lập trình** | Thấp (không tự gợi ý mã, khó tái cấu trúc mã). | Rất cao (tự động biên dịch, gợi ý mã, debugger trực quan). |
| **Mục đích sử dụng** | Hiểu bản chất quá trình biên dịch, viết script/CI-CD. | Phát triển phần mềm hằng ngày và dự án quy mô lớn. |

### 7.2. Trường dữ liệu `instance` vs `static` (`[Giáo trình - Mục 4.3.1, 4.3.7]`)
| Đặc điểm | Trường thể hiện (Instance field) | Trường tĩnh (Static field) |
| :--- | :--- | :--- |
| **Số lượng bản sao** | Mỗi đối tượng có **1 bản sao riêng biệt**. | Chỉ có **1 bản sao duy nhất** dùng chung cho toàn bộ lớp. |
| **Cách truy cập chuẩn** | Thông qua biến đối tượng (`e.getName()`). | Thông qua tên lớp (`Employee.nextId`). |
| **Vòng đời** | Tạo khi gọi `new`, hủy khi đối tượng bị thu gom rác (GC). | Tạo khi lớp được nạp vào JVM, tồn tại suốt thời gian chạy. |

### 7.3. Nạp chồng (Overloading) vs Ghi đè (Overriding) (`[Giáo trình - Mục 4.6.1, 5.1.2]`)
| Tiêu chí | Nạp chồng (Overloading) | Ghi đè (Overriding) |
| :--- | :--- | :--- |
| **Vị trí xảy ra** | Trong **cùng một lớp**. | Giữa **lớp cha (superclass)** và **lớp con (subclass)**. |
| **Danh sách tham số** | **Bắt buộc khác nhau** (về số lượng hoặc kiểu). | **Phải giống hệt nhau**. |
| **Kiểu trả về** | Có thể khác nhau. | Giống nhau hoặc là **kiểu con hiệp biến (covariant)**. |
| **Thời điểm liên kết** | Thời điểm biên dịch (**Static binding**). | Thời điểm chạy (**Dynamic binding**). |

---

## 8. 10 Câu hỏi ôn tập kèm đáp án

1. **Câu hỏi:** Tại sao khi khởi chạy chương trình Java bằng dòng lệnh `java`, ta không được ghi thêm phần mở rộng `.class`?
   * **Đáp án:** Vì lệnh `java` nhận vào **tên lớp (class name)** chứ không phải tên tệp vật lý. JVM sẽ tự động tìm kiếm tệp `.class` tương ứng (`[Giáo trình - Ch. 2 / trích dẫn Ch. 3]`).
2. **Câu hỏi:** Sự khác biệt cốt lõi giữa một *đối tượng (object)* và một *biến đối tượng (object variable)* là gì?
   * **Đáp án:** Biến đối tượng không trực tiếp chứa đối tượng mà chỉ lưu một **tham chiếu (reference)** trỏ tới đối tượng nằm ở vùng nhớ khác. Biến đối tượng có thể mang giá trị `null` khi không trỏ tới đối tượng nào (`[Giáo trình - Mục 4.2.1]`).
3. **Câu hỏi:** Kể tên 3 đặc tính cơ bản nhất để nhận diện một đối tượng trong lập trình hướng đối tượng (OOP).
   * **Đáp án:** (1) **Hành vi (Behavior)** – các phương thức có thể gọi; (2) **Trạng thái (State)** – dữ liệu lưu giữ hiện tại và phản ứng khi gọi phương thức; (3) **Định danh (Identity)** – khả năng phân biệt đối tượng này với đối tượng khác dù có cùng trạng thái và hành vi (`[Giáo trình - Mục 4.1.2]`).
4. **Câu hỏi:** Điều gì xảy ra nếu ta định nghĩa một constructor có tham số trong lớp `Student`, nhưng lại gọi `new Student()` ở hàm `main`?
   * **Đáp án:** Trình biên dịch sẽ báo lỗi. Java chỉ tự động cấp phát constructor không tham số mặc định khi lớp không hề có bất kỳ constructor tường minh nào khác (`[Giáo trình - Caution, Mục 4.6.3]`).
5. **Câu hỏi:** Nêu 2 ý nghĩa khác nhau của từ khóa `this` trong Java.
   * **Đáp án:** (1) Tham chiếu tới **tham số ngầm định** (đối tượng đang được xây dựng hoặc gọi phương thức), giúp phân biệt trường `this.salary` với tham số `salary`; (2) Dùng để **gọi một constructor khác** trong cùng lớp (`this(...)`) để tránh lặp mã (`[Giáo trình - Mục 4.6.3, 4.6.6]`).
6. **Câu hỏi:** Khác biệt giữa việc không khởi tạo tường minh *biến cục bộ (local variable)* và *trường thể hiện (instance field)* là gì?
   * **Đáp án:** Biến cục bộ **bắt buộc** phải khởi tạo trước khi đọc nếu không sẽ bị lỗi biên dịch. Trường thể hiện của lớp sẽ được tự động khởi tạo về giá trị mặc định: `0` (số), `false` (`boolean`), `null` (đối tượng) (`[Giáo trình - Note, Mục 4.6.2]`).
7. **Câu hỏi:** Vì sao sách nói rằng câu *"lớp con không kế thừa trường `private` của lớp cha"* đôi khi gây hiểu nhầm cho sinh viên?
   * **Đáp án:** Vì trên thực tế, mọi đối tượng `Manager` **đều có đủ** 3 trường dữ liệu `private` (`name`, `salary`, `hireDay`) của `Employee` bên trong vùng nhớ của nó; từ "không kế thừa" theo nghĩa hẹp của đặc tả chỉ muốn nói rằng mã lệnh bên trong `Manager` không thể truy cập trực tiếp các trường đó (`[Giáo trình - Mục 5.1]`).
8. **Câu hỏi:** Thế nào là *liên kết động (dynamic binding)* và những loại phương thức nào sử dụng *liên kết tĩnh (static binding)*?
   * **Đáp án:** Liên kết động là cơ chế JVM xác định phương thức cần gọi tại thời điểm chạy dựa trên kiểu thực tế của đối tượng. Các phương thức `private`, `static`, `final` và constructor sử dụng liên kết tĩnh (`[Giáo trình - Mục 5.1]`).
9. **Câu hỏi:** Từ khóa `final` có ý nghĩa gì khi đặt trước một khai báo lớp và trước một khai báo phương thức?
   * **Đáp án:** `final` trên lớp ngăn không cho bất kỳ lớp nào kế thừa nó (`extends`). `final` trên phương thức ngăn không cho các lớp con ghi đè (override) phương thức đó (`[Giáo trình - Mục 5.1]`).
10. **Câu hỏi:** Trong Java, phạm vi truy cập `protected` cho phép những thành phần nào truy cập?
    * **Đáp án:** Cho phép truy cập bởi: (1) chính lớp đó, (2) tất cả các lớp con (dù ở khác package), và (3) **mọi lớp khác nằm trong cùng package** (điểm này ít chặt chẽ hơn C++) (`[Giáo trình - Mục 5.1]`).

---

## 9. 5 Bài tập thực hành tăng dần độ khó (`[Kiến thức bổ sung - Thiết kế bởi Giảng viên]`)

### Bài 1 (Mức độ: Dễ – Môi trường IDE & Cấu trúc chương trình)
* **Yêu cầu:** Cài đặt Eclipse hoặc IntelliJ IDEA, tạo một dự án Java mới tên `JavaLab02`. Viết lại chương trình `Welcome.java` hiển thị tên của bạn, mã số sinh viên và ngày hiện tại (`LocalDate.now()`). Bao quanh dòng tiêu đề bằng các dấu `=` có độ dài khớp đúng với dòng chữ dài nhất.

### Bài 2 (Mức độ: Trung bình – Định nghĩa Lớp & Tính đóng gói)
* **Yêu cầu:** Thiết kế lớp `Book` gồm các trường `private`: `title` (`String`), `author` (`String`), `price` (`double`). Viết constructor khởi tạo đầy đủ, các phương thức getter/setter (kiểm tra `price >= 0` trong setter) và phương thức `applyDiscount(double percent)` để giảm giá sách. Viết hàm `main` tạo 3 cuốn sách và in thông tin trước/sau khi giảm giá.

### Bài 3 (Mức độ: Trung bình khá – Overloading, `this(...)` và `static` ID)
* **Yêu cầu:** Mở rộng lớp `Book` ở Bài 2 với:
  * Trường tĩnh `private static int nextIsbn = 1001;` để tự động cấp mã `isbn` duy nhất cho mỗi cuốn sách qua khối khởi tạo đối tượng `{ ... }`.
  * 3 constructor nạp chồng: (1) đầy đủ 3 tham số; (2) 2 tham số (`title`, `author`, mặc định giá `0.0`); (3) không tham số (`this("Unknown", "Unknown", 0.0)`).

### Bài 4 (Mức độ: Khá – Kế thừa, `super(...)` và Ghi đè phương thức)
* **Yêu cầu:** Tạo lớp `EBook` kế thừa từ lớp `Book` (`extends Book`). Bổ sung trường `private double fileSizeMB;` và `private String format;` (ví dụ: PDF, EPUB). Dùng `super(...)` để khởi tạo các thuộc tính lớp cha. Ghi đè phương thức `toString()` (với `@Override`) để hiển thị thêm dung lượng và định dạng tệp.

### Bài 5 (Mức độ: Nâng cao – Đa hình, Mảng lớp cha và Kiểm soát truy cập)
* **Yêu cầu:** Xây dựng một mảng `Book[] library` chứa lẫn lộn cả `Book` thông thường và `EBook`. Duyệt mảng bằng vòng lặp `for-each`:
  1. In thông tin từng cuốn sách bằng đa hình (`toString()`).
  2. Tính tổng giá trị toàn bộ thư viện.
  3. Dùng toán tử `instanceof` để đếm xem trong thư viện có bao nhiêu cuốn là `EBook` và tính tổng dung lượng lưu trữ (`fileSizeMB`) cần thiết.

---

## 10. Mini Project: Hệ thống Quản lý Nhân sự & Tính lương Đa cấp bậc (HR & Payroll System) (`[Kiến thức bổ sung - Thiết kế bởi Giảng viên]`)

### 10.1. Bối cảnh và Mục tiêu
Kết hợp toàn bộ kiến thức từ việc thiết lập dự án trên IDE (Ch. 2), đóng gói lớp & cơ chế khởi tạo `static`/instance block (Ch. 4) cho đến kế thừa & đa hình (Ch. 5) để xây dựng một hệ thống quản lý nhân sự hoàn chỉnh chạy trên Console.

### 10.2. Kiến trúc hệ thống (Sơ đồ lớp UML)
```mermaid
classDiagram
    class Employee {
        -static int nextId
        -int id
        -String name
        -double salary
        -LocalDate hireDay
        +getId() int
        +getName() String
        +getSalary() double
        +raiseSalary(double percent)
        +toString() String
    }
    class Manager {
        -double bonus
        +setBonus(double bonus)
        +getSalary() double
        +toString() String
    }
    class Developer {
        -int overtimeHours
        -static final double OT_RATE
        +setOvertimeHours(int hours)
        +getSalary() double
        +toString() String
    }
    class Executive {
        <<final>>
        -double stockOptions
        +getSalary() double
    }

    Manager --|> Employee
    Developer --|> Employee
    Executive --|> Manager
```

### 10.3. Yêu cầu kỹ thuật bắt buộc
1. **Tự động hóa mã nhân viên (Ch. 4.3.7 & 4.6.6):** Sử dụng `static` block để khởi tạo `nextId = 1000` và object initialization block `{ id = nextId++; }` trong lớp `Employee`.
2. **Constructor linh hoạt (Ch. 4.6.1 & 4.6.6):** Cung cấp ít nhất 2 constructor nạp chồng trong `Employee` sử dụng `this(...)`.
3. **Kế thừa & Đa hình (Ch. 5.1):**
   * `Manager.getSalary()` trả về `super.getSalary() + bonus`.
   * `Developer.getSalary()` trả về `super.getSalary() + (overtimeHours * OT_RATE)`.
   * Đánh dấu lớp `Executive` là `final` để ngăn kế thừa sâu hơn.
4. **Báo cáo tổng hợp (Ch. 5.1):** Tạo mảng `Employee[]` gồm ít nhất 5 nhân sự thuộc cả 4 loại lớp. Dùng vòng lặp `for-each` tăng lương $10\%$ cho tất cả, sau đó in bảng lương chi tiết và tổng quỹ lương công ty.

### 10.4. Tiêu chí đánh giá (Rubric)
| Tiêu chí | Trọng số | Yêu cầu đạt chuẩn |
| :--- | :---: | :--- |
| **Tổ chức dự án & IDE** | $15\%$ | Dự án chạy sạch trên IDE, chia tệp/lớp rõ ràng, tuân thủ chuẩn đặt tên Java. |
| **Đóng gói & Khởi tạo đối tượng** | $30\%$ | Toàn bộ trường là `private`; áp dụng đúng `static` block, instance block và `this(...)`. |
| **Kế thừa & Đa hình** | $35\%$ | Dùng đúng `extends`, `super(...)`, `@Override`, `final` và tính lương đa hình qua mảng `Employee[]`. |
| **Đầu ra & Chất lượng mã** | $20\%$ | Có Javadoc đầy đủ, kết quả console trình bày gọn gàng, không có cảnh báo biên dịch. |
