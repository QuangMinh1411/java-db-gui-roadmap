# TÓM TẮT BÀI GIẢNG: LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG TRONG JAVA (CHƯƠNG 6 & CHƯƠNG 7)

> **Tài liệu nguồn:** *Java: A Beginner's Guide* (Các trang được trích xuất trong Notebook: Ch. 6 từ tr. 187–229; Ch. 7 từ tr. 232–271).  
> **Lưu ý về nguồn dữ liệu:** Một số trang giữa (ví dụ: chi tiết mã nguồn `FailSoftArray`, `Queue` bản đầy đủ ở Ch. 6, hoặc ví dụ `TruckDemo` và một số hình minh họa không có trong bản trích xuất) không hiển thị đầy đủ; các phần đó sẽ được ghi chú rõ là **[Không có đầy đủ trong bản trích xuất]** hoặc **[Kiến thức bổ sung]**.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### 1.1. Mục tiêu học tập (Learning Objectives)
*Dựa trên mục "Key Skills & Concepts" (Ch. 6, tr. 187; Ch. 7, tr. 232):*
* **Chương 6 – Access Control & Method Overloading:**
  * Kiểm soát quyền truy cập vào các thành viên của lớp (class members) bằng `public`, `private` và hiểu cơ chế mặc định (default access).
  * Áp dụng nạp chồng phương thức (method overloading) và nạp chồng hàm tạo (constructor overloading) để triển khai tính đa hình (polymorphism) tại thời điểm biên dịch.
  * Hiểu khái niệm chữ ký phương thức (method signature).
* **Chương 7 – Inheritance Basics & Dynamic Method Dispatch:**
  * Hiểu cơ chế kế thừa (inheritance) cơ bản thông qua từ khóa `extends`, mối quan hệ lớp cha (superclass) – lớp con (subclass).
  * Biết cách sử dụng `super` để gọi hàm tạo (constructor) và thành viên của lớp cha, cũng như thứ tự thực thi constructor.
  * Nắm vững việc ghi đè phương thức (method overriding) và cơ chế điều phối phương thức động (dynamic method dispatch) để đạt được tính đa hình tại thời điểm chạy (run-time polymorphism).
  * Hiểu vai trò của lớp trừu tượng (abstract classes) và từ khóa `final`.

### 1.2. Kiến thức tiên quyết (Prerequisites)
* **[Nội dung giáo trình]** Đã nắm vững khái niệm cơ bản về Lớp (Class), Đối tượng (Object), Thực thể (Instance), và phương thức `main()` (nhắc lại ở Ch. 6, *Class Fundamentals*, tr. 188).
* **[Kiến thức bổ sung]** Hiểu các kiểu dữ liệu nguyên thủy (`int`, `double`, `boolean`...), mảng (arrays), câu lệnh điều khiển luồng và cú pháp gọi phương thức cơ bản trong Java.

---

## 2. Các khái niệm quan trọng và định nghĩa chính xác

| Khái niệm (Term) | Định nghĩa chính xác | Nguồn trích dẫn |
| :--- | :--- | :--- |
| **Access Modifier** (Bộ bổ nghĩa truy cập) | Từ khóa xác định cách các phần khác của chương trình có thể truy cập vào các thành viên của lớp. Java có 3 từ khóa: `public`, `private`, `protected` (và default khi không ghi gì). | Ch. 6, *Java's Access Modifiers*, tr. 189 |
| **Public Member** (Thành viên công khai) | Thành viên có thể được truy cập tự do bởi bất kỳ mã lệnh nào bên ngoài lớp định nghĩa nó. | Ch. 6, tr. 188–189 |
| **Private Member** (Thành viên riêng tư) | Thành viên chỉ có thể được truy cập bởi các phương thức/thành viên khác nằm *bên trong* cùng lớp đó. | Ch. 6, tr. 188–190 |
| **Default Access** (Truy cập mặc định) | Khi không khai báo access modifier. Trong các chương trình không chia package, quyền này tương đương `public`. (Chi tiết về `package` học ở Ch. 8). | Ch. 6, tr. 189 |
| **Encapsulation** (Tính đóng gói) | Liên kết dữ liệu với mã xử lý dữ liệu và kiểm soát quyền truy cập vào thành viên để biến lớp thành một "hộp đen" (black box), ngăn ngừa lạm dụng dữ liệu. | Ch. 6, tr. 188 |
| **Method Overloading** (Nạp chồng phương thức) | Hai hoặc nhiều phương thức trong cùng một lớp có **cùng tên** nhưng **khác nhau về danh sách tham số** (kiểu và/hoặc số lượng). Đây là một cách Java triển khai đa hình ("one interface, multiple methods"). | Ch. 6, *Method Overloading*, tr. 200, 204 |
| **Signature** (Chữ ký phương thức) | Là **tên phương thức cộng với danh sách tham số**. Chữ ký **không bao gồm** kiểu trả về (return type). | Ch. 6, *Ask the Expert*, tr. 205 |
| **Inheritance** (Kế thừa) | Cơ chế cho phép một lớp kế thừa các biến và phương thức của một lớp khác để tạo ra hệ thống phân cấp từ tổng quát đến chuyên biệt. | Ch. 7, tr. 232 |
| **Superclass** (Lớp cha) | Lớp được kế thừa bởi lớp khác. | Ch. 7, tr. 232 |
| **Subclass** (Lớp con) | Lớp thực hiện việc kế thừa (dùng từ khóa `extends`), là phiên bản chuyên biệt hơn của lớp cha. | Ch. 7, tr. 232–233 |
| **Method Overriding** (Ghi đè phương thức) | Khi một phương thức trong lớp con có **cùng kiểu trả về và chữ ký** với một phương thức trong lớp cha. Phiên bản ở lớp con sẽ che khuất (hide) phiên bản ở lớp cha. | Ch. 7, *Method Overriding*, tr. 256 |
| **Dynamic Method Dispatch** (Điều phối phương thức động) | Cơ chế mà việc gọi một phương thức bị ghi đè (overridden method) được phân giải tại **thời điểm chạy (run time)** thay vì thời điểm biên dịch (compile time), dựa trên kiểu của **đối tượng được tham chiếu**. | Ch. 7, *Overridden Methods Support Polymorphism*, tr. 259 |
| **Abstract Class** (Lớp trừu tượng) | Lớp chỉ định dạng tổng quát cho các lớp con chia sẻ, chứa ít nhất một phương thức trừu tượng (abstract method) không có phần cài đặt chi tiết. | Ch. 7, tr. 265 & Self Test Q7 |
| **`final`** | Từ khóa dùng để ngăn không cho một phương thức bị ghi đè (override) hoặc ngăn không cho một lớp bị kế thừa (inherit). | Ch. 7, *Using final*, tr. 269 & Self Test Q8 |

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Cơ chế Kiểm soát truy cập (Access Control) – Ch. 6, tr. 188–190
1. **Khai báo:** Access modifier phải được đặt **đầu tiên** (precede) trước phần khai báo kiểu của thành viên (ví dụ: `private int alpha;`).
2. **Bảo vệ dữ liệu ("Black Box"):** Biến thực thể (instance variable) nhạy cảm được đặt là `private`.
3. **Truy cập gián tiếp:** Mã bên ngoài muốn đọc/ghi biến `private` phải gọi thông qua các phương thức truy xuất (accessor methods như `setAlpha()` / `getAlpha()`). Bên trong các phương thức này, lập trình viên có thể kiểm tra điều kiện hợp lệ (ví dụ: kiểm tra giới hạn mảng như trong ý tưởng `FailSoftArray`, tr. 190).
4. **Kiểm tra khi biên dịch:** Nếu mã bên ngoài cố truy cập trực tiếp thành viên `private`, trình biên dịch Java sẽ báo lỗi vi phạm truy cập (access violation) và từ chối biên dịch.

### 3.2. Cơ chế Nạp chồng phương thức (Method Overloading) – Ch. 6, tr. 200–205
1. Lập trình viên khai báo nhiều phiên bản phương thức cùng tên trong một lớp, mỗi phiên bản có kiểu và/hoặc số lượng tham số khác nhau.
2. Khi chương trình gọi phương thức đó, trình biên dịch (compiler) kiểm tra **chữ ký** (tên + danh sách tham số) của lời gọi.
3. Trình biên dịch chọn đúng phiên bản phương thức khớp với đối số truyền vào tại **thời điểm biên dịch (compile time)**.

### 3.3. Cơ chế Kế thừa và `super` – Ch. 7, tr. 233–253
1. **Kế thừa:** Dùng cú pháp `class Subclass extends Superclass`. Java chỉ hỗ trợ **đơn kế thừa** (một lớp con chỉ có duy nhất 1 lớp cha trực tiếp), nhưng hỗ trợ kế thừa đa cấp (multilevel hierarchy) (tr. 235).
2. **Quyền truy cập:** Kế thừa **không** phá vỡ quyền `private`. Lớp con *bao gồm* các thành viên của lớp cha nhưng **không thể truy cập trực tiếp** các thành viên `private` của lớp cha; nó phải dùng các accessor method của lớp cha (tr. 235–236).
3. **Thứ tự gọi Constructor:** Trong hệ thống phân cấp lớp, các constructor hoàn thành việc thực thi theo thứ tự từ **lớp cha xuống lớp con** (from superclass to subclass). Vì `super()` phải là câu lệnh đầu tiên trong constructor lớp con, thứ tự này luôn đảm bảo dù bạn có tường minh gọi `super()` hay không (tr. 251).

### 3.4. Cơ chế Điều phối phương thức động (Dynamic Method Dispatch) – Ch. 7, tr. 259–260
1. Một biến tham chiếu kiểu **lớp cha** (`Sup supRef`) có thể trỏ tới một đối tượng của bất kỳ **lớp con** nào kế thừa từ nó (`Sub1`, `Sub2`) (tr. 252, 259).
2. Khi một phương thức bị ghi đè (như `who()`) được gọi thông qua biến tham chiếu lớp cha (`supRef.who()`), JVM **không** quyết định dựa trên kiểu của biến tham chiếu (`Sup`).
3. Tại **thời điểm chạy (run time)**, JVM kiểm tra **kiểu thực tế của đối tượng** mà `supRef` đang trỏ tới.
4. Phiên bản `who()` tương ứng của đối tượng đó sẽ được thực thi.

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Sơ đồ kiến trúc Kế thừa (`TwoDShape` & `Triangle`)
*Mô phỏng lại khái niệm từ **Figure 7-1** (Ch. 7, tr. 234) bằng Mermaid:*

```mermaid
classDiagram
    class TwoDShape {
        -double width
        -double height
        +showDim() void
        +area() double
    }
    class Triangle {
        +String style
        +area() double
        +showStyle() void
    }
    class Rectangle {
        +isSquare() boolean
        +area() double
    }
    TwoDShape <|-- Triangle : extends
    TwoDShape <|-- Rectangle : extends
```

### 4.2. Sơ đồ luồng Điều phối phương thức động (Dynamic Method Dispatch)
```mermaid
sequenceDiagram
    participant Main as DynDispDemo.main()
    participant Ref as supRef (type: Sup)
    participant Obj1 as Sup Object
    participant Obj2 as Sub1 Object
    participant Obj3 as Sub2 Object

    Main->>Ref: supRef = superOb
    Main->>Ref: supRef.who()
    Ref->>Obj1: Gọi who() tại Run-time
    Obj1-->>Main: "who() in Sup"

    Main->>Ref: supRef = subOb1
    Main->>Ref: supRef.who()
    Ref->>Obj2: Gọi who() tại Run-time
    Obj2-->>Main: "who() in Sub1"

    Main->>Ref: supRef = subOb2
    Main->>Ref: supRef.who()
    Ref->>Obj3: Gọi who() tại Run-time
    Obj3-->>Main: "who() in Sub2"
```

### 4.3. Bảng tổng hợp Access Modifiers (Trong phạm vi Ch. 6 & Ch. 7)
| Modifier | Trong cùng lớp (Same Class) | Lớp khác / Lớp con (cùng chương trình không chia package) | Nguồn |
| :--- | :---: | :---: | :--- |
| `public` | Có | Có | Ch. 6, tr. 189 |
| `default` (không ghi) | Có | Có *(lưu ý: sẽ thay đổi khi học package ở Ch. 8)* | Ch. 6, tr. 189 |
| `private` | Có | **Không** (kể cả lớp con) | Ch. 6, tr. 189; Ch. 7, tr. 235 |

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### Ví dụ 1: `public` vs `private` (Ch. 6, tr. 189–190)
```java
class MyClass {
  private int alpha; // private: chỉ truy cập bên trong MyClass
  public int beta;   // public: truy cập tự do từ bên ngoài
  int gamma;         // default: tương đương public khi chưa chia package

  // Accessor methods cho phép bên ngoài tương tác an toàn với alpha
  void setAlpha(int a) {
    alpha = a;
  }
  int getAlpha() {
    return alpha;
  }
}

class AccessDemo {
  public static void main(String[] args) {
    MyClass ob = new MyClass();
    ob.setAlpha(-99); // Hợp lệ: gọi thông qua phương thức của MyClass
    System.out.println("ob.alpha is " + ob.getAlpha());

    // ob.alpha = 10; // LỖI BIÊN DỊCH! alpha là private
    ob.beta = 88;     // Hợp lệ vì beta là public
    ob.gamma = 99;    // Hợp lệ vì gamma là default
  }
}
```
* **Kết quả mong đợi:**
  ```text
  ob.alpha is -99
  ```

### Ví dụ 2: Method Overloading (Ch. 6, tr. 200–201)
```java
class Overload {
  void ovlDemo() {
    System.out.println("No parameters");
  }
  void ovlDemo(int a) {
    System.out.println("One parameter: " + a);
  }
  int ovlDemo(int a, int b) {
    System.out.println("Two parameters: " + a + " " + b);
    return a + b;
  }
  double ovlDemo(double a, double b) {
    System.out.println("Two double parameters: " + a + " " + b);
    return a + b;
  }
}
```
* **Giải thích:** 4 phương thức cùng tên `ovlDemo` nhưng khác nhau về số lượng hoặc kiểu tham số. Hai phương thức cuối còn khác kiểu trả về (`int` và `double`), điều này hợp lệ *nhưng không phải yếu tố dùng để nạp chồng*.
* **Kết quả mong đợi (khi gọi trong `OverloadDemo`, tr. 201):**
  ```text
  No parameters

  One parameter: 2

  Two parameters: 4 6
  Result of ob.ovlDemo(4, 6): 10

  Two double parameters: 1.1 2.32
  Result of ob.ovlDemo(1.1, 2.32): 3.42
  ```

### Ví dụ 3: Dynamic Method Dispatch (Ch. 7, tr. 259–260)
```java
class Sup {
  void who() { System.out.println("who() in Sup"); }
}
class Sub1 extends Sup {
  void who() { System.out.println("who() in Sub1"); }
}
class Sub2 extends Sup {
  void who() { System.out.println("who() in Sub2"); }
}
class DynDispDemo {
  public static void main(String[] args) {
    Sup superOb = new Sup();
    Sub1 subOb1 = new Sub1();
    Sub2 subOb2 = new Sub2();
    Sup supRef; // Biến tham chiếu kiểu lớp cha

    supRef = superOb;
    supRef.who(); // Gọi who() của Sup

    supRef = subOb1;
    supRef.who(); // Gọi who() của Sub1

    supRef = subOb2;
    supRef.who(); // Gọi who() của Sub2
  }
}
```
* **Kết quả mong đợi:**
  ```text
  who() in Sup
  who() in Sub1
  who() in Sub2
  ```

---

## 6. Các lỗi phổ biến và cách tránh

1. **Truy cập trực tiếp thành viên `private` từ lớp khác hoặc lớp con:**
   * *Lỗi:* `ob.alpha = 10;` (Ch. 6, tr. 190) hoặc lớp con `Triangle` truy cập trực tiếp `width`, `height` bị khai báo `private` trong `TwoDShape` (Ch. 7, tr. 235).
   * *Cách tránh:* Cung cấp và sử dụng các phương thức getter/setter (`getWidth()`, `setWidth()`).
2. **Nạp chồng phương thức chỉ khác kiểu trả về (return type):**
   * *Lỗi:* Khai báo `int meth(int a, int b)` và `String meth(int a, int b)` trong cùng một lớp (Ch. 6, tr. 200 & Self Test Q5).
   * *Cách tránh:* Đảm bảo danh sách tham số (kiểu hoặc số lượng) phải khác nhau.
3. **Nhầm lẫn giữa Overloading và Overriding trong kế thừa:**
   * *Lỗi:* Nghĩ rằng `void show(String msg)` ở lớp con ghi đè `void show()` ở lớp cha (Ch. 7, tr. 258). Thực chất đó chỉ là *overloading*.
   * *Cách tránh:* Kiểm tra kỹ chữ ký (signature) phải giống hệt nhau. *(Kiến thức bổ sung: Nên dùng chú thích `@Override` trong Java hiện đại để trình biên dịch kiểm tra giúp).*
4. **Nạp chồng Varargs gây mơ hồ (Ambiguous Overloading):**
   * *Lỗi:* Khai báo `myMeth(double ... v)` và `myMeth(double d, double ... v)`, sau đó gọi `myMeth(1.1)` khiến trình biên dịch không biết chọn bản nào (Ch. 6, Self Test Q15).
   * *Cách tránh:* Thiết kế tham số rõ ràng, tránh chồng lấn chữ ký khi dùng `...`.

---

## 7. So sánh các phương pháp liên quan

| Tiêu chí | Method Overloading (Nạp chồng) | Method Overriding (Ghi đè) |
| :--- | :--- | :--- |
| **Vị trí khai báo** | Trong cùng một lớp (hoặc lớp con thêm chữ ký mới). | Giữa lớp cha (superclass) và lớp con (subclass). |
| **Chữ ký (Signature)** | **Bắt buộc khác** (kiểu và/hoặc số lượng tham số). | **Bắt buộc giống hệt** (cùng tên, cùng tham số). |
| **Kiểu trả về** | Có thể giống hoặc khác. | Phải giống (cùng return type trong phạm vi giáo trình). |
| **Thời điểm phân giải** | Thời điểm biên dịch (**Compile-time**). | Thời điểm chạy (**Run-time** via Dynamic Method Dispatch). |
| **Mục đích chính** | Đa hình tĩnh ("một tên chung cho nhiều kiểu dữ liệu"). | Đa hình động (lớp con tùy biến hành vi của lớp cha). |
| **Nguồn tham chiếu** | Ch. 6, tr. 200–205 | Ch. 7, tr. 256–261 |

---

## 8. 10 câu hỏi ôn tập kèm đáp án

*(Kết hợp từ Self Test Ch. 6 tr. 228–229, Ch. 7 tr. 269–271 và kiến thức trọng tâm trong tài liệu)*

1. **Cho `class X { private int count; }`. Lệnh `ob.count = 10;` trong `class Y` có hợp lệ không?**  
   *Đáp án:* Không. Thành viên `private` không thể truy cập từ bên ngoài lớp của nó (Ch. 6, Self Test Q1).
2. **Access modifier phải đặt ở vị trí nào trong khai báo thành viên?**  
   *Đáp án:* Đặt ngay trước (precede) phần khai báo kiểu của thành viên (Ch. 6, Self Test Q2).
3. **Chữ ký của phương thức (method signature) bao gồm những gì?**  
   *Đáp án:* Tên phương thức cộng với danh sách tham số (không bao gồm kiểu trả về) (Ch. 6, tr. 205 & Self Test Q11).
4. **Khai báo `int meth(int a, int b)` và `String meth(int a, int b)` trong cùng lớp có đúng không?**  
   *Đáp án:* Không đúng. Nạp chồng không thể chỉ khác nhau ở kiểu trả về (Ch. 6, Self Test Q5).
5. **Lớp cha (superclass) có quyền truy cập vào thành viên của lớp con (subclass) không?**  
   *Đáp án:* Không. Lớp cha không có thông tin gì về các lớp con của nó. Ngược lại, lớp con truy cập được các thành viên không phải `private` của lớp cha (Ch. 7, Self Test Q1).
6. **Làm cách nào để ngăn lớp con truy cập vào một thành viên của lớp cha?**  
   *Đáp án:* Khai báo thành viên đó là `private` (Ch. 7, Self Test Q3).
7. **Thứ tự thực thi constructor trong một hệ thống phân cấp kế thừa là gì?**  
   *Đáp án:* Từ lớp cha xuống lớp con (from superclass to subclass) (Ch. 7, tr. 251).
8. **Yếu tố nào quyết định phiên bản phương thức bị ghi đè sẽ được gọi trong Dynamic Method Dispatch?**  
   *Đáp án:* Kiểu thực tế của **đối tượng đang được tham chiếu** tại thời điểm chạy, không phải kiểu của biến tham chiếu (Ch. 7, tr. 259–260).
9. **Lớp trừu tượng (abstract class) là gì?**  
   *Đáp án:* Là lớp chứa ít nhất một phương thức trừu tượng (abstract method) (Ch. 7, Self Test Q7).
10. **Làm thế nào để ngăn một phương thức bị ghi đè hoặc ngăn một lớp bị kế thừa?**  
    *Đáp án:* Khai báo phương thức hoặc lớp đó với từ khóa `final` (Ch. 7, Self Test Q8).

---

## 9. 5 bài tập thực hành tăng dần độ khó

1. **[Dễ – Ch. 6] Bảo vệ dữ liệu (`Encapsulation`):**  
   Viết lớp `BankAccount` với biến `private double balance`. Cung cấp phương thức `deposit(double amount)`, `withdraw(double amount)` (chỉ cho rút nếu đủ tiền) và `getBalance()`. Thử truy cập trực tiếp `balance` từ `main()` để quan sát lỗi biên dịch.
2. **[Dễ – Ch. 6] Nạp chồng phương thức (`Overloading`):**  
   Tạo lớp `Calculator` có 3 phương thức cùng tên `add`: `add(int, int)`, `add(int, int, int)`, và `add(double, double)`. Gọi cả 3 trong `main()` và in kết quả.
3. **[Trung bình – Ch. 6] Lớp `Stack` an toàn (Dựa trên Ch. 6, Self Test Q3):**  
   Xây dựng lớp `Stack` lưu ký tự (`char`) theo nguyên tắc LIFO (First-In, Last-Out). Giữ mảng dữ liệu và chỉ số đỉnh ở trạng thái `private`, chỉ cung cấp `push(char ch)` và `pop()`.
4. **[Trung bình – Ch. 7] Kế thừa `TwoDShape` -> `Circle` (Dựa trên Ch. 7, Self Test Q2):**  
   Tạo lớp con `Circle` kế thừa từ `TwoDShape` (có `width`, `height` là `private` và getter/setter). Sử dụng `super(...)` trong constructor của `Circle` và cài đặt phương thức `area()` tính diện tích hình tròn ($\pi r^2$).
5. **[Khó – Ch. 7] Mảng đa hình (`Dynamic Method Dispatch`):**  
   Mở rộng ví dụ `TwoDShape` (Ch. 7, tr. 263). Tạo một mảng `TwoDShape[] shapes` chứa các đối tượng `Triangle`, `Rectangle` và `Circle`. Duyệt mảng bằng vòng lặp và gọi `shapes[i].area()` để kiểm chứng tính đa hình tại thời điểm chạy.

---

## 10. Mini Project: Hệ thống Quản lý Hình học 2D (Geometry Manager)

### Mô tả yêu cầu
Xây dựng một ứng dụng console bằng Java áp dụng đồng thời **Access Control**, **Method/Constructor Overloading**, **Inheritance**, và **Dynamic Method Dispatch**:
* **Lớp cha `TwoDShape`:**
  * Thuộc tính `private`: `width`, `height`, `name`.
  * Có ít nhất 2 constructor được **nạp chồng** (không tham số, đủ 3 tham số).
  * Getter/Setter kiểm soát dữ liệu (không cho phép gán kích thước âm).
  * Phương thức `area()` (trả về `double`) và `showDim()`.
* **Các lớp con (`Triangle`, `Rectangle`, `Circle`):**
  * Kế thừa `TwoDShape`, gọi constructor lớp cha bằng `super()`.
  * **Ghi đè (Override)** phương thức `area()` phù hợp với từng hình.
* **Lớp điều khiển `ShapeDemo`:**
  * Khởi tạo mảng `TwoDShape[]` lưu nhiều hình khác nhau.
  * Duyệt mảng để in tên hình, kích thước và diện tích thông qua biến tham chiếu lớp cha (Dynamic Method Dispatch).
  * Viết phương thức nạp chồng `printInfo(TwoDShape s)` và `printInfo(TwoDShape s, String note)` để trình diễn Method Overloading.