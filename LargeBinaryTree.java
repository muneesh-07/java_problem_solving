import java.util.*;

class TreeNode {
    int data;
    TreeNode left, right;
    TreeNode(int d) { data = d; }
}

public class LargeBinaryTree {

    // Build Complete Binary Tree from array (level order)
    public static TreeNode buildTree(int[] arr) {
        if (arr.length == 0) return null;

        TreeNode root = new TreeNode(arr[0]);
        Queue<TreeNode> queue = new LinkedList<>();
        queue.add(root);

        int i = 1;
        while (i < arr.length) {
            TreeNode current = queue.poll();

            if (i < arr.length) {
                current.left = new TreeNode(arr[i++]);
                queue.add(current.left);
            }
            if (i < arr.length) {
                current.right = new TreeNode(arr[i++]);
                queue.add(current.right);
            }
        }
        return root;
    }

    // Iterative Inorder Traversal
    public static void inorderIterative(TreeNode root) {
        Stack<TreeNode> stack = new Stack<>();
        TreeNode current = root;

        while (current != null || !stack.isEmpty()) {
            while (current != null) {
                stack.push(current);
                current = current.left;
            }

            current = stack.pop();
            System.out.print(current.data + " ");
            current = current.right;
        
    }

    // Iterative Level Order Traversal (Breadth First)
    public static void levelOrder(TreeNode root) {
        if (root == null) return;

        Queue<TreeNode> queue = new LinkedList<>();
        queue.add(root);

        while (!queue.isEmpty()) {
            TreeNode current = queue.poll();
            System.out.print(current.data + " ");
            if (current.left != null) queue.add(current.left);
            if (current.right != null) queue.add(current.right);
        }
    }

    public static void main(String[] args) {
        // Simulate large number of nodes (e.g., 1 to 1000)
        int n = 10;
        int[] nodes = new int[n];
        for (int i = 0; i < n; i++) {
            nodes[i] = i + 1;
        }

        TreeNode root = buildTree(nodes);

        System.out.print("Inorder Traversal (first 5 nodes): ");
        inorderIterative(root);
        System.out.println();

        System.out.print("Level Order Traversal (first 5 nodes): ");
        levelOrder(root);
        System.out.println();
    }
}