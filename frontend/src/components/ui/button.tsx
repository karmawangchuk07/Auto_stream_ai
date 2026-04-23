import { cva, type VariantProps } from "class-variance-authority";
import type { ButtonHTMLAttributes } from "react";
import { cn } from "../../lib/utils";

const buttonVariants = cva(
  "inline-flex items-center justify-center rounded-xl px-4 py-2 font-medium transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#00D9A3]",
  {
    variants: {
      variant: {
        primary: "bg-[#00D9A3] text-black hover:shadow-[0_0_24px_rgba(0,217,163,0.45)]",
        ghost: "border border-white/10 bg-transparent text-white hover:border-[#6C47FF] hover:text-[#CFC4FF]",
      },
    },
    defaultVariants: {
      variant: "primary",
    },
  },
);

type Props = ButtonHTMLAttributes<HTMLButtonElement> & VariantProps<typeof buttonVariants>;

export function Button({ className, variant, ...props }: Props) {
  return <button className={cn(buttonVariants({ variant }), className)} {...props} />;
}
