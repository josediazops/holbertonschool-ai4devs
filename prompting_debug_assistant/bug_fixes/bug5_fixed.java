class Bug5 {
    public static double average(int[] scores) {
        int sum = 0;
        for (int s : scores) {
            sum += s;
        }
        return (double) sum / scores.length;
    }

    public static boolean isPassing(String status) {
        return "PASS".equals(status);
    }

    public static void main(String[] args) {
        int[] scores = {90, 85, 70, 61};
        System.out.println(average(scores));
        System.out.println(average(scores) == 76.5 ? "PASS" : "FAIL");

        String status = new String("PASS");
        System.out.println(isPassing(status));
        System.out.println(isPassing(status) ? "PASS" : "FAIL");
    }
}