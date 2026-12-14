// SPDX-License-Identifier: GPL-2.0-only
#include <linux/module.h>
#include <linux/fs.h>
#include <linux/miscdevice.h>
static ssize_t cryolab_read(struct file *file, char __user *buf, size_t n, loff_t *pos)
{
    static const char message[] = "CryoPG virtual read-only device\n";
    return simple_read_from_buffer(buf,n,pos,message,sizeof(message)-1);
}
static const struct file_operations ops = { .owner=THIS_MODULE, .read=cryolab_read, .llseek=no_llseek };
static struct miscdevice dev = { .minor=MISC_DYNAMIC_MINOR, .name="cryolab", .fops=&ops, .mode=0440 };
static int __init cryolab_init(void) { return misc_register(&dev); }
static void __exit cryolab_exit(void) { misc_deregister(&dev); }
module_init(cryolab_init);
module_exit(cryolab_exit);
MODULE_LICENSE("GPL");
MODULE_DESCRIPTION("CryoPG read-only virtual training device");
